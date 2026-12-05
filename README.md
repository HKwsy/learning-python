# Learning Python — 新手練習項目

我學 Python 嘅第一個項目：三個細程式，全部只用 Python 內置功能，唔使裝任何嘢。

## 檔案

| 檔案 | 做咩 |
| --- | --- |
| `guess_number.py` | 猜數字遊戲：電腦隨機諗一個 1 到 100 嘅數字，你估中為止 |
| `password_generator.py` | 隨機密碼生成器：自訂長度，生成字母 + 數字 + 符號嘅密碼 |
| `todo.py` | 待辦清單：用指令加嘢、睇清單、劃走已做完嘅事，存喺 `todos.txt` |

## 點樣跑

電腦裝好 Python 3 之後，喺呢個資料夾入面跑：

```bash
python3 guess_number.py
python3 password_generator.py
python3 todo.py add 買牛奶
python3 todo.py list
python3 todo.py done 1
```

## 學到咩

- `input` / `print`、變數、迴圈、`if` 判斷
- `random`、`string`、`sys`、`os` 呢啲內置模組
- 讀寫文字檔案
