"""
Script trích xuất frame từ video với tần suất 1 giây 1 khung hình
Tự động tính toán frame interval dựa trên FPS của video
"""

import cv2
import os
import time
import argparse
from datetime import datetime, timedelta


def extract_frames_1s_interval(video_path, output_folder="extracted_frames_1s"):
    """
    Trích xuất frame từ video với khoảng cách 1 giây

    Args:
        video_path: Đường dẫn tới file video
        output_folder: Thư mục lưu frame được trích xuất
    """

    # Kiểm tra file video
    if not os.path.exists(video_path):
        print(f"❌ Không tìm thấy file video: {video_path}")
        return

    print(f"🎬 === TRÍCH XUẤT FRAME MỖI 1 GIÂY ===")
    print(f"📹 Video: {video_path}")

    # Mở video
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Không thể mở video: {video_path}")
        return

    # Lấy thông tin video
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration_seconds = total_frames / fps

    print(f"📊 Thông tin video:")
    print(f"  - Resolution: {width}x{height}")
    print(f"  - FPS: {fps}")
    print(f"  - Total frames: {total_frames}")
    print(
        f"  - Duration: {duration_seconds:.1f} seconds ({duration_seconds/60:.1f} minutes)")

    # Tính toán frame interval (1 giây = fps * 1)
    frame_interval = fps * 1
    total_extracted_frames = (total_frames // frame_interval) + 1

    print(f"🔢 Frame extraction:")
    print(f"  - Frame interval: {frame_interval} frames (1 second)")
    print(f"  - Estimated extracted frames: {total_extracted_frames}")

    # Tạo thư mục output
    os.makedirs(output_folder, exist_ok=True)
    print(f"📁 Output folder: {output_folder}/")

    # Bắt đầu trích xuất
    print(f"\n🚀 Bắt đầu trích xuất frames...")
    start_time = time.time()

    extracted_count = 0
    current_frame = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Kiểm tra xem có phải frame cần trích xuất không
        if current_frame % frame_interval == 0:
            # Tính thời gian trong video
            time_in_video = current_frame / fps
            minutes = int(time_in_video // 60)
            seconds = int(time_in_video % 60)

            # Tạo tên file
            filename = f"frame_{current_frame:06d}_time_{minutes:02d}m{seconds:02d}s.jpg"
            filepath = os.path.join(output_folder, filename)

            # Lưu frame
            cv2.imwrite(filepath, frame)
            extracted_count += 1

            print(
                f"  ✅ Extracted frame {extracted_count}: {filename} (time: {time_in_video:.1f}s)")

        current_frame += 1

        # Progress update mỗi 500 frames (giảm xuống vì 1s sẽ có nhiều frame hơn)
        if current_frame % 500 == 0:
            progress = (current_frame / total_frames) * 100
            print(
                f"     Progress: {progress:.1f}% ({current_frame}/{total_frames})")

    # Kết thúc
    cap.release()
    processing_time = time.time() - start_time

    print(f"\n🎉 === HOÀN THÀNH ===")
    print(f"📊 Kết quả:")
    print(f"  - Tổng frames đã xử lý: {current_frame}")
    print(f"  - Frames đã trích xuất: {extracted_count}")
    print(f"  - Thời gian xử lý: {processing_time:.1f} seconds")
    print(
        f"  - Tốc độ xử lý: {current_frame/processing_time:.0f} frames/second")
    print(f"  - Khoảng cách giữa các frame: 1 giây")
    print(f"  - Output folder: {output_folder}/")

    # Tạo summary file
    summary_file = os.path.join(output_folder, "extraction_summary.txt")
    with open(summary_file, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("FRAME EXTRACTION SUMMARY (1 SECOND INTERVAL)\n")
        f.write("=" * 60 + "\n\n")

        f.write(f"Video: {video_path}\n")
        f.write(
            f"Extraction time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Processing duration: {processing_time:.1f} seconds\n\n")

        f.write("VIDEO INFO:\n")
        f.write(f"- Resolution: {width}x{height}\n")
        f.write(f"- FPS: {fps}\n")
        f.write(f"- Total frames: {total_frames}\n")
        f.write(f"- Duration: {duration_seconds:.1f} seconds\n\n")

        f.write("EXTRACTION SETTINGS:\n")
        f.write(f"- Frame interval: {frame_interval} frames (1 second)\n")
        f.write(f"- Extracted frames: {extracted_count}\n")
        f.write(f"- Output folder: {output_folder}/\n\n")

        f.write("EXTRACTED FRAMES:\n")
        f.write("-" * 40 + "\n")

        # Liệt kê các frame đã trích xuất
        frame_files = [f for f in os.listdir(
            output_folder) if f.endswith('.jpg')]
        frame_files.sort()

        for i, frame_file in enumerate(frame_files, 1):
            # Parse thời gian từ tên file
            try:
                parts = frame_file.split('_')
                frame_num = int(parts[1])
                time_sec = frame_num / fps
                f.write(f"{i:3d}. {frame_file} (video time: {time_sec:.1f}s)\n")
            except:
                f.write(f"{i:3d}. {frame_file}\n")

    print(f"📄 Summary file created: {summary_file}")


def main():
    """
    Hàm main với argument parser
    """
    parser = argparse.ArgumentParser(
        description='Trích xuất frame từ video mỗi 1 giây')
    parser.add_argument('video_path', help='Đường dẫn tới file video')
    parser.add_argument('-o', '--output', default='extracted_frames_1s',
                        help='Thư mục output (default: extracted_frames_1s)')

    args = parser.parse_args()

    extract_frames_1s_interval(args.video_path, args.output)


if __name__ == "__main__":
    # Có thể sử dụng với command line arguments hoặc hardcode path

    # Cách 1: Sử dụng command line arguments
    # python extract_frames_1s.py "path/to/video.mp4" -o "output_folder"

    # Cách 2: Hardcode path (uncomment và chỉnh sửa path)
    # video_path = "video/DFO_ch1_20250718100054_20250718110054.mp4"  # Thay đổi path này
    # extract_frames_1s_interval(video_path)

    # Cách 3: Tự động detect video file trong thư mục hiện tại
    video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv']
    current_dir = os.getcwd()

    # Tìm file video đầu tiên trong thư mục
    found_video = None
    for file in os.listdir(current_dir):
        if any(file.lower().endswith(ext) for ext in video_extensions):
            found_video = file
            break

    if found_video:
        print(f"🔍 Found video file: {found_video}")
        print(f"💡 Sử dụng video này để trích xuất frames...")
        extract_frames_1s_interval(found_video)
    else:
        print("📺 Không tìm thấy file video trong thư mục hiện tại.")
        print("💡 Cách sử dụng:")
        print("   1. python extract_frames_1s.py 'path/to/video.mp4'")
        print("   2. Hoặc đặt file video vào thư mục hiện tại và chạy lại")
        print("   3. Hoặc uncomment và chỉnh sửa video_path trong code")
