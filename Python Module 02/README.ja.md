*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 02 — Garden Guardian

## 概要

入力値の検証、組み込み例外と独自の例外、`raise`、`try/except`、`finally` による後処理。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_first_exception.py`](ex0/ft_first_exception.py) | 文字列を整数に変換する際の `ValueError` を捕捉します。 |
| ex1 | [`ft_raise_exception.py`](ex1/ft_raise_exception.py) | 温度が 0〜40°C の範囲外なら `ValueError` を送出します。 |
| ex2 | [`ft_different_errors.py`](ex2/ft_different_errors.py) | `ValueError`、`ZeroDivisionError`、`FileNotFoundError`、`TypeError` を処理します。 |
| ex3 | [`ft_custom_errors.py`](ex3/ft_custom_errors.py) | 独自の例外を定義し、共通の基底クラスで捕捉します。 |
| ex4 | [`ft_finally_block.py`](ex4/ft_finally_block.py) | 入力の検証に失敗した場合も `finally` で水やりシステムを閉じます。 |

## 使用方法

Python 3.10 以降で、モジュールのルートから演習を個別に実行します。

```sh
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

### コードの確認

モジュールのルートで実行します。

```sh
flake8 .
mypy .
```

ex2 では、文字列と整数を意図的に加算するため、`mypy` が型エラーを報告します。実行時には `TypeError` を捕捉します。

## 参考資料

- **42 Garden Guardian の課題文** — 各演習の要件と出力例。[PDF](../subjects/Python%20Module%2002.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用

Pythonの概念について説明してもらいました。
