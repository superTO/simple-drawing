import cv2
import pydirectinput
import keyboard
import time

# --- 這裡設定你要解析的圖片路徑 ---
# 建議先去網路上下載一張「簡單的、單色的、高對比的剪影圖」測試
YOUR_IMAGE_FILE = './image/images.jpg'

def generate_paths_from_image(image_path, target_width=300):
    """
    讀取圖片並解析所有層級的輪廓（包含內部細節）。
    """
    # 1. 讀取圖片並轉為灰階
    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"Error: 找不到圖片 {image_path}")
        return []

    # 2. 影像預處理
    # 使用大津演算法 (Otsu's Binarization) 自動尋找最佳閾值，並反轉顏色
    _, binary = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # 3. 調整尺寸並維持比例
    h, w = binary.shape
    aspect_ratio = h / w
    target_height = int(target_width * aspect_ratio)
    resized_img = cv2.resize(binary, (target_width, target_height), interpolation=cv2.INTER_AREA)

    # 4. 尋找輪廓
    # RETR_TREE: 檢索所有輪廓並重建完整的階層結構
    # CHAIN_APPROX_SIMPLE: 壓縮水平、垂直和對角線段，僅保留端點以提升效率
    contours, _ = cv2.findContours(resized_img, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # 5. 生成座標路徑
    paths = []
    canvas_offset_x = 500 
    canvas_offset_y = 300

    for contour in contours:
        # 過濾雜訊：若輪廓點數過少則忽略
        if len(contour) < 5:
            continue
            
        path = []
        for point in contour:
            x, y = point[0]
            path.append((int(x + canvas_offset_x), int(y + canvas_offset_y)))
        
        # 閉合輪廓
        path.append(path[0])
        paths.append(path)

    return paths

def draw_cool_art_fast(paths):
    """
    以極快的速度在遊戲中畫出路徑
    """
    pydirectinput.PAUSE = 0.001 # 將 pydirectinput 的預設延遲降到最低

    for stroke in paths:
        if not stroke or len(stroke) < 2:
            continue
        
        # 1. 移動到起點
        pydirectinput.moveTo(stroke[0][0], stroke[0][1])
        # 我們這裡不加 sleep，追求極速

        # 2. 下筆
        pydirectinput.mouseDown(button='left')
        
        # 3. 拖曳
        for point in stroke[1:]:
            pydirectinput.moveTo(point[0], point[1])
            # 不在點與點之間 sleep

        # 4. 提筆
        pydirectinput.mouseUp(button='left')

    print("繪製完成！")

if __name__ == "__main__":
    print(f"正在從圖片 {YOUR_IMAGE_FILE} 生成路徑...")
    paths_data = generate_paths_from_image(YOUR_IMAGE_FILE, target_width=300) # 設定目標寬度
    
    if not paths_data:
        print("沒有生成的路徑，程式結束。")
        exit()

    print(f"圖片解析完成，共解析出 {len(paths_data)} 筆劃。")
    print("準備好後，按下 F9 鍵開始繪圖...")
    
    keyboard.wait('f9')
    
    print("偵測到 F9")
    # 開始繪圖
    start_time = time.time()
    draw_cool_art_fast(paths_data)
    end_time = time.time()
    print(f"耗時: {end_time - start_time:.2f} 秒。")