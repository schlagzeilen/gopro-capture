#!/usr/bin/env python3
"""
GoPro Video Stream Viewer
Connects to a GoPro camera via WiFi and displays the live video stream.
"""

import cv2
import requests
import time
import sys
import argparse
from urllib.parse import urljoin


class GoProStream:
    def __init__(self, gopro_ip="10.5.5.9", gopro_port=8080):
        """
        Initialize GoPro stream connection.

        Args:
            gopro_ip: IP address of the GoPro camera (default: 10.5.5.9)
            gopro_port: Port for GoPro API (default: 8080)
        """
        self.gopro_ip = gopro_ip
        self.gopro_port = gopro_port
        self.base_url = f"http://{gopro_ip}:{gopro_port}"
        self.stream_url = f"udp://{gopro_ip}:8554"

    def start_preview(self):
        """Start the preview stream on the GoPro."""
        try:
            # Start preview using GoPro API
            url = urljoin(self.base_url, "/gopro/camera/stream/start")
            response = requests.get(url, timeout=5)

            if response.status_code == 200:
                print(f"✓ Preview stream started on GoPro")
                return True
            else:
                print(f"⚠ Failed to start preview: Status {response.status_code}")
                return False
        except requests.exceptions.RequestException as e:
            print(f"✗ Error connecting to GoPro: {e}")
            print(f"  Make sure you're connected to the GoPro WiFi network")
            return False

    def stop_preview(self):
        """Stop the preview stream on the GoPro."""
        try:
            url = urljoin(self.base_url, "/gopro/camera/stream/stop")
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print("✓ Preview stream stopped")
        except requests.exceptions.RequestException as e:
            print(f"⚠ Error stopping preview: {e}")

    def get_camera_info(self):
        """Get basic camera information."""
        try:
            url = urljoin(self.base_url, "/gopro/camera/state")
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print("✓ Connected to GoPro camera")
                return True
            return False
        except requests.exceptions.RequestException:
            return False

    def display_stream(self, save_to_file=None):
        """
        Display the video stream from GoPro.

        Args:
            save_to_file: Optional filename to save the stream to
        """
        print(f"\nConnecting to stream at {self.stream_url}...")

        # Open the video stream using OpenCV
        cap = cv2.VideoCapture(self.stream_url, cv2.CAP_FFMPEG)

        if not cap.isOpened():
            print("✗ Failed to open video stream")
            print("  Trying alternative stream URL...")
            # Try alternative UDP stream
            self.stream_url = f"udp://@{self.gopro_ip}:8554"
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


def main():
    parser = argparse.ArgumentParser(
        description='Display and optionally record video stream from GoPro camera'
    )
    parser.add_argument(
        '--ip',
        default='10.5.5.9',
        help='GoPro IP address (default: 10.5.5.9)'
    )
    parser.add_argument(
        '--port',
        type=int,
        default=8080,
        help='GoPro API port (default: 8080)'
    )
    parser.add_argument(
        '--save',
        metavar='FILENAME',
        help='Save stream to video file (e.g., output.mp4)'
    )
    parser.add_argument(
        '--no-start',
        action='store_true',
        help='Don\'t send start command to GoPro (stream already running)'
    )

    args = parser.parse_args()

    print("=" * 60)
    print("GoPro Video Stream Viewer")
    print("=" * 60)

    # Create GoPro stream instance
    gopro = GoProStream(gopro_ip=args.ip, gopro_port=args.port)

    # Check connection
    print(f"\nConnecting to GoPro at {args.ip}:{args.port}...")
    if not args.no_start:
        if not gopro.get_camera_info():
            print("\n✗ Cannot connect to GoPro")
            print("\nTroubleshooting:")
            print("  1. Make sure you're connected to the GoPro WiFi network")
            print("  2. Check if the GoPro is turned on")
            print("  3. Try accessing http://10.5.5.9:8080 in your browser")
            print("  4. Use --ip option if your GoPro has a different IP")
            return 1

        # Start preview stream
        if not gopro.start_preview():
            print("\n⚠ Could not start preview via API")
            print("  Attempting to connect to existing stream...")
            time.sleep(1)

    # Give the camera a moment to start streaming
    time.sleep(2)

    # Display the stream
    try:
        success = gopro.display_stream(save_to_file=args.save)
    finally:
        # Stop preview
        if not args.no_start:
            gopro.stop_preview()

    if success:
        print("\n✓ Done!")
        return 0
    else:
        print("\n✗ Failed to display stream")
        return 1


if __name__ == "__main__":
    sys.exit(main())
