import time
import pydirectinput
import keyboard

# 定義要畫的「路徑」 (一組一組的座標點)
# 每一個 list 代表「一筆畫」，滑鼠會按住左鍵沿著裡面的座標依序拖曳
paths = [
    # 畫臉部輪廓 (多邊形)
    [(400, 300), (600, 300), (650, 400), (600, 520), (400, 520), (350, 400), (400, 300)],
    # 畫左眼 (直線)
    [(450, 350), (450, 420)],
    # 畫右眼 (直線)
    [(550, 350), (550, 420)],
    # 畫嘴巴 (折線)
    [(430, 460), (460, 490), (500, 500), (540, 490), (570, 460)]
]

def draw_lines_in_mspaint():
    for stroke in paths:
        if not stroke:
            continue
        
        # 1. 走到這筆畫的起點
        start_x, start_y = stroke[0]
        pydirectinput.moveTo(start_x, start_y)
        time.sleep(0.02)
        
        # 2. 按下左鍵 (下筆)
        pydirectinput.mouseDown(button='left')
        time.sleep(0.02)
        
        # 3. 保持左鍵按下，依序拖曳到後續的點
        for point in stroke[1:]:
            pydirectinput.moveTo(point[0], point[1])
            # 拖曳速度，數字越大畫越慢
            time.sleep(0.02) 
            
        # 4. 這筆畫結束，鬆開左鍵 (提筆)
        pydirectinput.mouseUp(button='left')
        time.sleep(0.1)

    print("繪製完成！")

if __name__ == "__main__":
    print("請打開「小畫家」，選好筆刷與粗細。")
    print("準備好後，按下 F9 鍵開始畫線...")
    
    keyboard.wait('f9')
    
    print("偵測到 F9，開始繪圖！")
    draw_lines_in_mspaint()