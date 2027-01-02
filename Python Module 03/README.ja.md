*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 03 — Data Quest

## 概要

Python のリスト、タプル、集合、辞書、ジェネレーター、内包表記。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_command_quest.py`](ex0/ft_command_quest.py) | `sys.argv` からコマンドライン引数を取得し、個数を数えます。 |
| ex1 | [`ft_score_analytics.py`](ex1/ft_score_analytics.py) | 整数のスコアをリストに格納し、`try/except` で不正な入力を処理して統計量を求めます。 |
| ex2 | [`ft_coordinate_system.py`](ex2/ft_coordinate_system.py) | 座標のタプルをアンパックし、3 次元空間の 2 点間の距離を求めます。 |
| ex3 | [`ft_achievement_tracker.py`](ex3/ft_achievement_tracker.py) | 集合の和・積・差を求めます。 |
| ex4 | [`ft_inventory_system.py`](ex4/ft_inventory_system.py) | `品名:数量` の入力を辞書にまとめ、在庫の合計数を求めます。 |
| ex5 | [`ft_data_stream.py`](ex5/ft_data_stream.py) | `yield` と `next()` でイベントを 1 件ずつ生成・取得します。 |
| ex6 | [`ft_data_alchemist.py`](ex6/ft_data_alchemist.py) | リストと辞書の内包表記で名前を整形し、スコアを絞り込みます。 |

## 使用方法

Python 3.10 以降で、モジュールのルートから演習を個別に実行します。

```sh
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

各演習は次の方法でも直接実行できます。

```sh
chmod +x ex1/ft_score_analytics.py
./ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
```

### コードの確認

モジュールのルートで実行します。

```sh
flake8 .
mypy .
```

## 参考資料

- [42 — Data Quest (課題文, PDF)](../subjects/Python%20Module%2003.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用
