# cart-checkout

購物車結帳系統，支援分類折扣與優惠券。

## 安裝依賴

需要 Python 3.11+。

**使用 uv（推薦）：**
```bash
uv sync
```

**使用 pip：**
```bash
pip install pytest
```

## 執行程式

```bash
# uv
uv run python checkout.py input.txt

# pip
python checkout.py input.txt
```

### input.txt 格式

```
2015.11.11|0.7|電子        # 折扣：日期|折扣率|分類

1*ipad:2399.00             # 商品：數量*名稱:單價
12*啤酒:25.00

2015.11.11                 # 結帳日期
2016.3.2 1000 200          # 優惠券：到期日 滿額 折抵
```

## 執行測試

```bash
# uv
uv run pytest

# pip
pytest
```
