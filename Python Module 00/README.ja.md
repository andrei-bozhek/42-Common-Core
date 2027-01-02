*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 00 — Growing Code

## 概要

コンソール入出力、整数演算、条件分岐、ループ、再帰、型注釈。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_hello_garden.py`](ex0/ft_hello_garden.py) | `print()` でメッセージを表示します。 |
| ex1 | [`ft_garden_name.py`](ex1/ft_garden_name.py) | `input()` で名前を読み取り、f 文字列で出力を整形します。 |
| ex2 | [`ft_plot_area.py`](ex2/ft_plot_area.py) | 2 つの入力値を整数に変換し、掛け合わせて面積を求めます。 |
| ex3 | [`ft_harvest_total.py`](ex3/ft_harvest_total.py) | 3 日分の収穫量を整数に変換し、合計を求めます。 |
| ex4 | [`ft_plant_age.py`](ex4/ft_plant_age.py) | `if/else` で植物の生育日数が 60 日を超えたかを判定します。 |
| ex5 | [`ft_water_reminder.py`](ex5/ft_water_reminder.py) | 前回の水やりから 2 日を超えたかを判定します。 |
| ex6 | [ループ版](ex6/ft_count_harvest_iterative.py)、[再帰版](ex6/ft_count_harvest_recursive.py) | ループと再帰関数の両方で日数を数えます。 |
| ex7 | [`ft_seed_inventory.py`](ex7/ft_seed_inventory.py) | 型注釈を付けた関数で、単位に応じて在庫情報を整形します。 |

## 使用方法

Python 3.10 以降で、モジュールのルートからテストメニューを起動します。

```sh
PYTHONPATH=ex0:ex1:ex2:ex3:ex4:ex5:ex6:ex7 python3 main.py
```

各演習は `0`〜`7`、全演習は `a` を選択します。`6` ではループ版と再帰版を順に実行します。

個別の関数を直接呼び出すこともできます。

```sh
python3 -c 'from ex0.ft_hello_garden import ft_hello_garden; ft_hello_garden()'
```

### コードの確認

モジュールのルートで実行します。

```sh
flake8 .
mypy .
```

## 参考資料

- **42 Growing Code の課題文** — 各演習の要件と出力例。[PDF](../subjects/Python%20Module%2000.pdf)
- **W3Schools** — コード例と練習問題で Python の基礎を学べます。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用

AIは使用していません。
