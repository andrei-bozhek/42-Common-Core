*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 01 — Code Cultivation

## 概要

Python のクラス、インスタンスメソッド、カプセル化、継承、クラスメソッド、静的メソッド。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_garden_intro.py`](ex0/ft_garden_intro.py) | `if __name__ == "__main__"` で直接実行時の処理を指定します。 |
| ex1 | [`ft_garden_data.py`](ex1/ft_garden_data.py) | インスタンス属性と表示用メソッドを持つ `Plant` クラスを定義します。 |
| ex2 | [`ft_plant_growth.py`](ex2/ft_plant_growth.py) | メソッドでインスタンス属性を更新し、成長量を求めます。 |
| ex3 | [`ft_plant_factory.py`](ex3/ft_plant_factory.py) | `__init__` で複数のオブジェクトを初期化します。 |
| ex4 | [`ft_garden_security.py`](ex4/ft_garden_security.py) | ゲッターとセッターで属性を管理し、更新時に値を検証します。 |
| ex5 | [`ft_plant_types.py`](ex5/ft_plant_types.py) | `Plant` を継承し、メソッドをオーバーライドします。 |
| ex6 | [`ft_garden_analytics.py`](ex6/ft_garden_analytics.py) | インスタンスごとにメソッドの呼び出し回数を記録し、クラスメソッドと静的メソッドを定義します。 |

## 使用方法

Python 3.10 以降で、モジュールのルートから演習を個別に実行します。

```sh
python3 ex0/ft_garden_intro.py
python3 ex1/ft_garden_data.py
python3 ex2/ft_plant_growth.py
python3 ex3/ft_plant_factory.py
python3 ex4/ft_garden_security.py
python3 ex5/ft_plant_types.py
python3 ex6/ft_garden_analytics.py
```

### コードの確認

モジュールのルートで実行します。

```sh
flake8 .
mypy .
```

## 参考資料

- **42 Code Cultivation の課題文** — 各演習の要件と出力例。[PDF](../subjects/Python%20Module%2001.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用

Pythonの概念について説明してもらいました。
