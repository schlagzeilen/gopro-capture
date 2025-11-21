#!/usr/bin/env python3
"""
GoPro Video Stream Viewer
Connects to a GoPro camera via WiFi and displays the live video stream.
Uses the official Open GoPro Python SDK.
"""

import cv2
import time
import sys
import argparse
import asyncio
from pathlib import Path

try:
    from open_gopro import WirelessGoPro, Params
    from open_gopro.exceptions import GoProError
except ImportError:
    print("✗ Error: open_gopro package not installed")
    print("  Install with: pip install open-gopro")
    sys.exit(1)


class GoProStreamViewer:
    """GoPro stream viewer using official Open GoPro SDK."""

    def __init__(self, identifier=None):
        """
        Initialize GoPro stream viewer.

        Args:
            identifier: Optional camera identifier (serial number or name)
        """
        self.identifier = identifier
        self.gopro = None
        self.stream_url = None

    async def connect(self):
        """Connect to GoPro camera via WiFi."""
        try:
            print("\nSearching for GoPro camera...")

            # Connect to GoPro
            if self.identifier:
                self.gopro = WirelessGoPro(target=self.identifier)
            else:
                self.gopro = WirelessGoPro()

            await self.gopro.open()

            # Get camera info
            info = await self.gopro.ble_command.get_hardware_info()
            print(f"✓ Connected to GoPro: {info.model_name}")
            print(f"  Serial: {info.serial_number}")
            print(f"  Firmware: {info.firmware_version}")

            return True

        except GoProError as e:
            print(f"✗ Failed to connect to GoPro: {e}")
            print("\nTroubleshooting:")
            print("  1. Make sure GoPro is turned on")
            print("  2. Ensure WiFi is enabled on the GoPro")
            print("  3. Connect to GoPro WiFi network first")
            print("  4. Make sure Bluetooth is enabled on your computer")
            return False

    async def start_stream(self):
        """Start the preview stream."""
        try:
            print("\nStarting preview stream...")

            # Enable WiFi if not already enabled
            await self.gopro.ble_command.enable_wifi_ap(enable=True)

            # Start preview stream
            await self.gopro.ble_command.set_shutter(shutter=Params.Toggle.DISABLE)
            response = await self.gopro.http_command.set_preview_stream(mode=Params.Toggle.ENABLE)

            if response.is_ok:
                # Get stream URL
                self.stream_url = f"udp://0.0.0.0:8554"
                print(f"✓ Preview stream started")
                print(f"  Stream URL: {self.stream_url}")
                return True
            else:
                print(f"✗ Failed to start stream: {response}")
                return False

        except GoProError as e:
            print(f"✗ Error starting stream: {e}")
            return False

    async def stop_stream(self):
        """Stop the preview stream."""
        try:
            if self.gopro:
                await self.gopro.http_command.set_preview_stream(mode=Params.Toggle.DISABLE)
                print("✓ Preview stream stopped")
        except GoProError as e:
            print(f"⚠ Error stopping stream: {e}")

    async def disconnect(self):
        """Disconnect from GoPro."""
        try:
            if self.gopro:
                await self.gopro.close()
                print("✓ Disconnected from GoPro")
        except GoProError as e:
            print(f"⚠ Error disconnecting: {e}")

    def display_stream(self, save_to_file=None):
        """
        Display the video stream from GoPro.

        Args:
            save_to_file: Optional filename to save the stream to
        """
        if not self.stream_url:
            print("✗ Stream URL not available")
            return False

        print(f"\nConnecting to stream at {self.stream_url}...")

        # Open the video stream using OpenCV
        cap = cv2.VideoCapture(self.stream_url, cv2.CAP_FFMPEG)

        if not cap.isOpened():
            print("✗ Failed to open video stream")
            print("  Waiting for stream to become available...")
            time.sleep(2)
            cap = cv2.VideoCapture(self.stream_url, cv2.CAP_FFMPEG)

            if not cap.isOpened():
                print("✗ Could not connect to video stream")
                return False

        print("✓ Stream connected!")
        print("\nControls:")
        print("  - Press 'q' to quit")
        print("  - Press 's' to save current frame")
        if save_to_file:
            print(f"  - Recording to: {save_to_file}")

        # Setup video writer if saving
        writer = None
        if save_to_file:
            # Get video properties
            fps = int(cap.get(cv2.CAP_PROP_FPS)) or 30
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            writer = cv2.VideoWriter(save_to_file, fourcc, fps, (width, height))
            print(f"✓ Recording started: {fps} FPS, {width}x{height}")

        frame_count = 0
        start_time = time.time()

        try:
            while True:
                ret, frame = cap.read()

                if not ret:
                    print("✗ Failed to receive frame")
                    break

                frame_count += 1

                # Calculate and display FPS
                elapsed_time = time.time() - start_time
                if elapsed_time > 0:
                    fps_display = frame_count / elapsed_time
                    cv2.putText(frame, f"FPS: {fps_display:.1f}", (10, 30),
                               cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

                # Display the frame
                cv2.imshow('GoPro Stream', frame)

                # Save frame if recording
                if writer:
                    writer.write(frame)

                # Handle keyboard input
                key = cv2.waitKey(1) & 0xFF

                if key == ord('q'):
                    print("\n✓ Stopping stream...")
                    break
                elif key == ord('s'):
                    timestamp = time.strftime("%Y%m%d-%H%M%S")
                    filename = f"gopro_frame_{timestamp}.jpg"
                    cv2.imwrite(filename, frame)
                    print(f"✓ Frame saved: {filename}")

        except KeyboardInterrupt:
            print("\n✓ Stream interrupted by user")

        finally:
            # Cleanup
            cap.release()
            if writer:
                writer.release()
                print(f"✓ Video saved: {save_to_file}")
            cv2.destroyAllWindows()

            # Display statistics
            elapsed_time = time.time() - start_time
            if elapsed_time > 0:
                avg_fps = frame_count / elapsed_time
                print(f"\nStatistics:")
                print(f"  - Total frames: {frame_count}")
                print(f"  - Duration: {elapsed_time:.1f}s")
                print(f"  - Average FPS: {avg_fps:.1f}")

        return True


async def async_main():
    """Main async function."""
    parser = argparse.ArgumentParser(
        description='Display and optionally record video stream from GoPro camera using Open GoPro SDK'
    )
    parser.add_argument(
        '--identifier',
        help='GoPro identifier (serial number or name). If not specified, connects to first found.'
    )
    parser.add_argument(
        '--save',
        metavar='FILENAME',
        help='Save stream to video file (e.g., output.mp4)'
    )

    args = parser.parse_args()

    print("=" * 70)
    print("GoPro Video Stream Viewer (Official Open GoPro SDK)")
    print("=" * 70)

    # Create GoPro stream viewer
    viewer = GoProStreamViewer(identifier=args.identifier)

    try:
        # Connect to GoPro
        if not await viewer.connect():
            return 1

        # Start preview stream
        if not await viewer.start_stream():
            return 1

        # Give the camera a moment to start streaming
        print("\nWaiting for stream to stabilize...")
        await asyncio.sleep(3)

        # Display the stream (runs in sync mode)
        success = viewer.display_stream(save_to_file=args.save)

        # Stop stream
        await viewer.stop_stream()

        if success:
            print("\n✓ Done!")
            return 0
        else:
            print("\n✗ Failed to display stream")
            return 1

    except KeyboardInterrupt:
        print("\n✓ Interrupted by user")
        return 0

    finally:
        # Cleanup
        await viewer.disconnect()


def main():
    """Entry point."""
    try:
        return asyncio.run(async_main())
    except KeyboardInterrupt:
        print("\n✓ Interrupted")
        return 0


if __name__ == "__main__":
    sys.exit(main())
