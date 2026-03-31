# How to use

- 環境設定
```uv
uv sync
```

- 執行
    - 需先設定好要畫的圖片
```
uv run gpt3.py
```

## 缺點

無法畫太複雜的圖, 最好用黑白兩色的圖

## 測試歷程

1. 成功繪圖(gpt3.py)
2. 嘗試用Canny替代threshold(效果沒有變好)
3. 嘗試使用填色把雙線塗黑(效果不好) (gpt4.py註解的部分)

## 修改重點

```
        # 過濾雜訊：若輪廓點數過少則忽略
        if len(contour) < 5:
            continue
```

## 結論

用threshold就能完成簡單會圖不需要使用Canny替代threshold