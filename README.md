# 🎬 Frame Extractor Suite - Trích xuất frame theo khoảng thời gian

Bộ công cụ Python để trích xuất frames từ video với các khoảng thời gian khác nhau: **1 giây**, **5 giây**, và **10 giây**.

## 📦 Các Script có sẵn

| Script               | Khoảng cách | Output folder mặc định | Mô tả                              |
| -------------------- | ----------- | ---------------------- | ---------------------------------- |
| `ExtractFrame1s.py`  | 1 giây      | `extracted_frames_1s`  | Chi tiết cao nhất, nhiều frame     |
| `ExtractFrame5s.py`  | 5 giây      | `extracted_frames_5s`  | Cân bằng giữa chi tiết và số lượng |
| `extractframe10s.py` | 10 giây     | `extracted_frames_10s` | Tối ưu cho tổng quan nhanh         |

## 📋 Tính năng chung

- ✅ Trích xuất frame theo khoảng thời gian cố định (1s/5s/10s)
- ✅ Tự động tính toán frame interval dựa trên FPS
- ✅ Hiển thị thông tin chi tiết về video
- ✅ Theo dõi tiến trình xử lý real-time
- ✅ Tạo file summary chi tiết cho mỗi lần chạy
- ✅ Hỗ trợ nhiều định dạng video (MP4, DAV, AVI, MOV, MKV, WMV, FLV)
- ✅ Đặc biệt tối ưu cho file MP4 và DAV (camera giám sát)
- ✅ Tự động phát hiện video trong thư mục hiện tại
- ✅ Đặt tên file có timestamp dễ hiểu

## 🎥 Hỗ trợ định dạng video

### Định dạng được hỗ trợ đầy đủ:
- **MP4** - Định dạng phổ biến nhất, tương thích tốt
- **DAV** - File từ camera giám sát (DVR/NVR systems)
- **AVI** - Định dạng truyền thống Windows
- **MOV** - Định dạng Apple QuickTime
- **MKV** - Container mở, chất lượng cao
- **WMV** - Windows Media Video
- **FLV** - Flash Video

### Lưu ý đặc biệt cho file DAV:
- File DAV từ camera giám sát có thể có metadata đặc biệt
- Script tự động xử lý và trích xuất frame chính xác
- Hỗ trợ DAV từ các hệ thống: Hikvision, Dahua, XMEye, v.v.
- Thời gian trong tên file được tính chính xác theo timeline gốc

## 🔧 Yêu cầu hệ thống

### Python Version
- Python 3.7 hoặc cao hơn

### 🐍 Tạo Python Environment (Khuyến khích)

#### Phương pháp 1: Sử dụng venv (Built-in)
```bash
# Tạo virtual environment
python -m venv frame_extractor_env

# Kích hoạt environment
# Windows:
frame_extractor_env\Scripts\activate
# macOS/Linux:
source frame_extractor_env/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt
```

#### Phương pháp 2: Sử dụng conda
```bash
# Tạo conda environment
conda create -n frame_extractor python=3.9

# Kích hoạt environment
conda activate frame_extractor

# Cài đặt dependencies
pip install -r requirements.txt
```

### 📦 Cài đặt Dependencies

#### Từ requirements.txt (Khuyến khích)
```bash
pip install -r requirements.txt
```

#### Cài đặt thủ công
```bash
pip install opencv-python>=4.5.0
pip install numpy>=1.19.0
```

### ✅ Kiểm tra cài đặt
```bash
python -c "import cv2; print('OpenCV version:', cv2.__version__)"
python -c "import numpy; print('NumPy version:', numpy.__version__)"
```

## 📖 Cách sử dụng

### 🚀 Lựa chọn script phù hợp

**Chọn script dựa trên mục đích:**

- **ExtractFrame1s.py** - Phân tích chi tiết, chuyển động nhanh, highlight reel
- **ExtractFrame5s.py** - Cân bằng tốt cho hầu hết các trường hợp
- **extractframe10s.py** - Tổng quan nhanh, video dài, tiết kiệm dung lượng

### Phương pháp 1: Command Line Arguments (Khuyến khích)

```bash
# Script 1 giây (nhiều frame nhất)
python ExtractFrame1s.py "video.mp4" -o "frames_1s"
python ExtractFrame1s.py "camera_recording.dav" -o "frames_1s"

# Script 5 giây (cân bằng)
python ExtractFrame5s.py "video.mp4" -o "frames_5s"
python ExtractFrame5s.py "surveillance.dav" -o "frames_5s"

# Script 10 giây (ít frame nhất)
python extractframe10s.py "video.mp4" -o "frames_10s"
python extractframe10s.py "security_cam.dav" -o "frames_10s"

# Cú pháp chung
python [script_name] "đường_dẫn_video.[mp4|dav]" -o "thư_mục_output"
```

### Phương pháp 2: Tự động phát hiện video

Đặt file video vào cùng thư mục với scripts và chạy:

```bash
# Tự động tìm video và xử lý
python ExtractFrame1s.py     # Mỗi 1 giây
python ExtractFrame5s.py     # Mỗi 5 giây  
python extractframe10s.py    # Mỗi 10 giây
```

### Phương pháp 3: Hardcode path trong code

Mở script tương ứng và uncomment dòng:

```python
video_path = "video/your_video.mp4"  # Thay đổi path này
# hoặc
video_path = "video/camera_record.dav"  # Cho file camera giám sát
# Sau đó gọi hàm tương ứng:
# extract_frames_1s_interval(video_path)   # Cho 1s
# extract_frames_5s_interval(video_path)   # Cho 5s  
# extract_frames_10s_interval(video_path)  # Cho 10s
```

## 📁 Cấu trúc Output

### Script 1 giây (ExtractFrame1s.py)
```
extracted_frames_1s/
├── frame_000000_time_00m00s.jpg    # Frame tại giây 0
├── frame_000030_time_00m01s.jpg    # Frame tại giây 1 (FPS=30)
├── frame_000060_time_00m02s.jpg    # Frame tại giây 2
├── frame_000090_time_00m03s.jpg    # Frame tại giây 3
├── ...
└── extraction_summary.txt          # File tóm tắt
```

### Script 5 giây (ExtractFrame5s.py)  
```
extracted_frames_5s/
├── frame_000000_time_00m00s.jpg    # Frame tại giây 0
├── frame_000150_time_00m05s.jpg    # Frame tại giây 5
├── frame_000300_time_00m10s.jpg    # Frame tại giây 10
├── frame_000450_time_00m15s.jpg    # Frame tại giây 15
├── ...
└── extraction_summary.txt          # File tóm tắt
```

### Script 10 giây (extractframe10s.py)
```
extracted_frames_10s/
├── frame_000000_time_00m00s.jpg    # Frame tại giây 0
├── frame_000300_time_00m10s.jpg    # Frame tại giây 10  
├── frame_000600_time_00m20s.jpg    # Frame tại giây 20
├── frame_000900_time_00m30s.jpg    # Frame tại giây 30
├── ...
└── extraction_summary.txt          # File tóm tắt
```

### Quy tắc đặt tên file

```
frame_{frame_number:06d}_time_{minutes:02d}m{seconds:02d}s.jpg
```

**Ví dụ với video FPS=30:**
- **1s script**: `frame_000030_time_00m01s.jpg` → Frame số 30, thời điểm 1 giây
- **5s script**: `frame_000150_time_00m05s.jpg` → Frame số 150, thời điểm 5 giây  
- **10s script**: `frame_000300_time_00m10s.jpg` → Frame số 300, thời điểm 10 giây

## 📊 So sánh Output cho video 5 phút (FPS=30)

| Script | Khoảng cách | Tổng frames trích xuất | Dung lượng ước tính* |
| ------ | ----------- | ---------------------- | -------------------- |
| 1s     | 1 giây      | ~300 frames            | ~30-60 MB            |
| 5s     | 5 giây      | ~60 frames             | ~6-12 MB             |
| 10s    | 10 giây     | ~30 frames             | ~3-6 MB              |

*_Dung lượng phụ thuộc vào resolution và chất lượng video_

## 📊 Thông tin hiển thị

### Trong quá trình xử lý (ví dụ script 5s):
```
🎬 === TRÍCH XUẤT FRAME MỖI 5 GIÂY ===
📹 Video: video/sample.mp4  
📊 Thông tin video:
  - Resolution: 1920x1080
  - FPS: 30
  - Total frames: 9000
  - Duration: 300.0 seconds (5.0 minutes)
🔢 Frame extraction:
  - Frame interval: 150 frames (5 seconds)  
  - Estimated extracted frames: 61
📁 Output folder: extracted_frames_5s/

🚀 Bắt đầu trích xuất frames...
  ✅ Extracted frame 1: frame_000000_time_00m00s.jpg (time: 0.0s)
  ✅ Extracted frame 2: frame_000150_time_00m05s.jpg (time: 5.0s)
     Progress: 33.3% (3000/9000)
  ✅ Extracted frame 3: frame_000300_time_00m10s.jpg (time: 10.0s)
  ...
```

### Kết quả cuối cùng:
```
🎉 === HOÀN THÀNH ===
📊 Kết quả:
  - Tổng frames đã xử lý: 9000
  - Frames đã trích xuất: 61
  - Thời gian xử lý: 45.2 seconds
  - Tốc độ xử lý: 199 frames/second
  - Khoảng cách giữa các frame: 5 giây
  - Output folder: extracted_frames_5s/
📄 Summary file created: extracted_frames_5s/extraction_summary.txt
```

## 📄 File Summary

Mỗi lần chạy sẽ tạo file `extraction_summary.txt` chứa:

- Thông tin video (resolution, FPS, duration)
- Cài đặt trích xuất
- Danh sách tất cả frames đã trích xuất
- Thời gian xử lý
- Metadata chi tiết

## ⚙️ Tùy chỉnh

### Thay đổi khoảng cách thời gian

Để thay đổi từ 10 giây sang giá trị khác, sửa dòng:

```python
frame_interval = fps * 10  # Thay 10 thành số giây mong muốn
```

### Định dạng output khác

Để lưu PNG thay vì JPG:

```python
filename = f"frame_{current_frame:06d}_time_{minutes:02d}m{seconds:02d}s.png"
```

## 🚀 Ví dụ sử dụng

### 📋 Setup nhanh (Từ đầu)
```bash
# 1. Clone hoặc download project
# 2. Tạo và kích hoạt virtual environment
python -m venv frame_extractor_env
frame_extractor_env\Scripts\activate  # Windows

# 3. Cài đặt dependencies
pip install -r requirements.txt

# 4. Chạy script
python ExtractFrame5s.py "your_video.mp4"
```

### Ví dụ 1: Video ngắn với từng loại script
```bash
# Chi tiết cao (mỗi 1 giây) - File MP4
python ExtractFrame1s.py "short_video.mp4" -o "detailed_frames"

# Cân bằng (mỗi 5 giây) - File DAV từ camera
python ExtractFrame5s.py "camera_footage.dav" -o "surveillance_frames"

# Tổng quan (mỗi 10 giây) - File MP4
python extractframe10s.py "long_video.mp4" -o "overview_frames"
```

### Ví dụ 2: Xử lý file camera giám sát (DAV)
```bash
# Trích xuất từ file DAV với các khoảng thời gian khác nhau
python ExtractFrame1s.py "security_cam_20240101.dav" -o "security_detailed"
python ExtractFrame5s.py "security_cam_20240101.dav" -o "security_balanced"
python extractframe10s.py "security_cam_20240101.dav" -o "security_overview"
```

### Ví dụ 3: Video dài với output folder tùy chỉnh
```bash
# Chọn script phù hợp với video dài - MP4
python extractframe10s.py "long_movie.mp4" -o "movie_overview"
python ExtractFrame5s.py "long_movie.mp4" -o "movie_detailed"

# Xử lý file DAV dài từ camera 24/7
python extractframe10s.py "24h_surveillance.dav" -o "daily_overview"
python ExtractFrame5s.py "nighttime_record.dav" -o "security_check"
```

### Ví dụ 4: Batch processing nhiều video (MP4 & DAV)
```bash
# Xử lý nhiều video MP4 cùng lúc
python ExtractFrame5s.py "video1.mp4" -o "frames_video1"
python ExtractFrame5s.py "video2.mp4" -o "frames_video2"

# Xử lý nhiều file DAV từ camera khác nhau
python ExtractFrame5s.py "cam1_20240801.dav" -o "frames_cam1"
python ExtractFrame5s.py "cam2_20240801.dav" -o "frames_cam2"
python ExtractFrame5s.py "cam3_20240801.dav" -o "frames_cam3"
```

### Ví dụ 5: Workflow hoàn chỉnh
```bash
# 1. Tạo environment và cài đặt
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 2. Test với video mẫu (MP4 hoặc DAV)
python ExtractFrame5s.py "test_video.mp4"
# hoặc
python ExtractFrame5s.py "test_camera.dav"

# 3. Kiểm tra kết quả
dir extracted_frames_5s  # Windows
ls extracted_frames_5s/  # macOS/Linux

# 4. Xem summary
type extracted_frames_5s\extraction_summary.txt  # Windows
cat extracted_frames_5s/extraction_summary.txt   # macOS/Linux
```

## 🔍 Troubleshooting

### ❌ Lỗi Environment & Installation

#### "python không được nhận dạng là lệnh"
```bash
# Cài đặt Python từ python.org
# Hoặc thêm Python vào PATH
# Kiểm tra: python --version
```

#### Lỗi "No module named cv2"
```bash
# Kích hoạt virtual environment trước
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Sau đó cài đặt lại
pip install opencv-python
```

#### Lỗi "pip not found"
```bash
# Cài đặt pip
python -m ensurepip --upgrade
# Hoặc
python get-pip.py
```

### ❌ Lỗi Video Processing

#### "Không tìm thấy file video"
- Kiểm tra đường dẫn file có đúng không
- Đảm bảo file tồn tại và có quyền đọc
- Sử dụng đường dẫn tuyệt đối: `C:\Videos\video.mp4`

#### "Không thể mở video"  
- File video có thể bị hỏng
- Định dạng video không được hỗ trợ
- Thử với video khác để test
- Cài đặt lại OpenCV: `pip install --upgrade opencv-python`

#### Script chạy nhưng không tạo frames
- Kiểm tra quyền ghi vào thư mục output
- Đảm bảo đủ dung lượng ổ cứng
- Video có thể quá ngắn (< khoảng thời gian trích xuất)

### ❌ Lỗi Performance

#### Script chạy chậm
```bash
# Kiểm tra version OpenCV
python -c "import cv2; print(cv2.__version__)"

# Cài đặt version tối ưu
pip uninstall opencv-python
pip install opencv-python-headless  # Không có GUI, nhanh hơn
```

#### Hết bộ nhớ (Out of Memory)
- Sử dụng script với khoảng cách lớn hơn (10s thay vì 1s)
- Xử lý video ngắn hơn
- Đóng các ứng dụng khác

## 🎯 Performance Tips

- **Video lớn**: Script tự động hiển thị progress mỗi 1000 frames
- **Tốc độ**: Thường đạt 100-500 frames/giây tùy thuộc phần cứng
- **Memory**: Script xử lý từng frame một, không load toàn bộ video vào RAM

## 📝 License

Free to use and modify.

## 🤝 Đóng góp

Mọi đóng góp và cải thiện đều được hoan nghênh!

---

**🔗 Links hữu ích:**
- [OpenCV Documentation](https://docs.opencv.org/)
- [Python argparse](https://docs.python.org/3/library/argparse.html)

**📧 Contact:** Để lại issue nếu gặp vấn đề!
