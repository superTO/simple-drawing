import cv2
import numpy as np
import pydirectinput
import keyboard
import time


### 使用Canny替代threshold
def generate_paths_from_image(image_path, target_width=300):
    # 1. 讀取圖片，轉為灰階
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"找不到圖片: {image_path}")
        return []

    # 2. 影像處理：改用 Canny 邊緣檢測
    # 先進行輕微模糊減少雜訊，再提取單像素寬度的邊緣
    blurred = cv2.GaussianBlur(img, (3, 3), 0)
    binary = cv2.Canny(blurred, 100, 200) 

    # 3. 調整圖片大小
    height, width = binary.shape
    aspect_ratio = height / width
    target_height = int(target_width * aspect_ratio)
    resized_img = cv2.resize(binary, (target_width, target_height))

    # 4. 尋找輪廓 (改用 RETR_LIST 以抓取所有線條)
    contours, _ = cv2.findContours(resized_img, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)

    # 5. 將輪廓轉為路徑座標清單 (其餘邏輯不變)
    paths = []
    canvas_offset_x = 500 
    canvas_offset_y = 300

    for contour in contours:
        if len(contour) < 5: continue # 過濾噪點
        path = []
        for point in contour:
            x, y = point[0]
            path.append((int(x + canvas_offset_x), int(y + canvas_offset_y)))
        if path:
            path.append(path[0])
        paths.append(path)

    return paths

### 使用填色把雙線塗黑(效果不好)
# def generate_paths_from_image(image_path, target_width=300, fill_step=2):
#     # 1. 讀取與二值化
#     img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
#     if img is None: return []

#     # 背景白轉黑，線條黑轉白 (255 是我們要畫的部分)
#     _, binary = cv2.threshold(img, 200, 255, cv2.THRESH_BINARY_INV)

#     # 2. 閉運算 (Closing)：將靠近的雙重線接合成實心塊
#     # kernel 大小決定了能接合多寬的縫隙，(5,5) 通常足以應對一般雙重線
#     kernel = np.ones((5, 5), np.uint8)
#     binary = cv2.morphologyEx(binary, cv2.MORPH_CLOSE, kernel)

#     # 3. 調整尺寸
#     h, w = binary.shape
#     aspect_ratio = h / w
#     target_height = int(target_width * aspect_ratio)
#     resized = cv2.resize(binary, (target_width, target_height))

#     # 4. 水平掃描線邏輯
#     paths = []
#     canvas_offset_x = 500 
#     canvas_offset_y = 300

#     # 每隔 fill_step 行掃描一次，減少遊戲內繪製時間
#     for y in range(0, target_height, fill_step):
#         row = resized[y, :]
#         is_drawing = False
#         start_x = -1
        
#         for x in range(target_width):
#             # 偵測到黑色像素 (255) 且尚未開始記錄
#             if row[x] == 255 and not is_drawing:
#                 start_x = x
#                 is_drawing = True
#             # 偵測到白色背景 (0) 且正在記錄中，表示一段線段結束
#             elif row[x] == 0 and is_drawing:
#                 paths.append([
#                     (start_x + canvas_offset_x, y + canvas_offset_y),
#                     (x + canvas_offset_x, y + canvas_offset_y)
#                 ])
#                 is_drawing = False
        
#         # 處理行尾仍是黑色的情況
#         if is_drawing:
#             paths.append([
#                 (start_x + canvas_offset_x, y + canvas_offset_y),
#                 (target_width - 1 + canvas_offset_x, y + canvas_offset_y)
#             ])

#     return paths

def draw_cool_art_fast(paths):
    """
    執行自動繪製邏輯。
    """
    pydirectinput.PAUSE = 0.001 

    for stroke in paths:
        if not stroke:
            continue
        
        # 移動至起點
        pydirectinput.moveTo(stroke[0][0], stroke[0][1])
        
        # 開始繪製
        pydirectinput.mouseDown(button='left')
        for x, y in stroke[1:]:
            pydirectinput.moveTo(x, y)
        pydirectinput.mouseUp(button='left')

    print("繪製任務完成。")

if __name__ == "__main__":
    YOUR_IMAGE_FILE = './image/images.jpg'
    
    print(f"正在解析影像: {YOUR_IMAGE_FILE}")
    paths_data = generate_paths_from_image(YOUR_IMAGE_FILE, target_width=400)
    
    if not paths_data:
        print("未偵測到有效路徑。")
        exit()

    print(f"解析完成。總計筆劃: {len(paths_data)}")
    print("等待 F9 鍵啟動...")
    
    keyboard.wait('f9')
    
    start_time = time.time()
    draw_cool_art_fast(paths_data)
    print(f"執行耗時: {time.time() - start_time:.2f} 秒。")