*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 02 — Garden Guardian

## 概要

Garden Guardian は、菜園の監視と水やりを題材に Python の例外処理を学ぶ課題です。
5 つの演習を通じて、温度データの検証、組み込み例外、独自の例外クラス、
`finally` による後処理を扱います。
各スクリプトでは、エラーを処理してプログラムの実行を続ける方法を示します。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_first_exception.py`](ex0/ft_first_exception.py) | 温度の文字列を整数に変換し、不正な入力による `ValueError` を捕捉します。 |
| ex1 | [`ft_raise_exception.py`](ex1/ft_raise_exception.py) | 0〜40°C（両端を含む）の温度を受け付け、範囲外の値には `ValueError` を送出します。 |
| ex2 | [`ft_different_errors.py`](ex2/ft_different_errors.py) | `ValueError`、`ZeroDivisionError`、`FileNotFoundError`、`TypeError` を発生させて捕捉し、正常に完了する操作も示します。 |
| ex3 | [`ft_custom_errors.py`](ex3/ft_custom_errors.py) | 既定のメッセージを持つ `GardenError`、`PlantError`、`WaterError` を定義し、共通の親クラスでも個別の例外を捕捉します。 |
| ex4 | [`ft_finally_block.py`](ex4/ft_finally_block.py) | 水やりの前に植物名を検証し、成功時にもエラー後の早期リターン時にも `finally` で水やりシステムを閉じます。 |

## 使用方法

Python 3.10 以降を使用します。リポジトリのルートからモジュールのディレクトリへ移動し、
試したい演習のスクリプトを直接実行します。

```sh
cd "Python Module 02"
python3 ex4/ft_finally_block.py
```

モジュールのディレクトリで、全 5 演習を順に実行するには次のコマンドを使います。

```sh
for script in ex[0-4]/ft_*.py; do
    python3 "$script" || break
done
```

### コードの確認

`flake8` と `mypy` をインストールした環境で、モジュールのディレクトリから実行します。

```sh
flake8 ex[0-4]/ft_*.py
mypy --disallow-untyped-defs ex[0-4]/ft_*.py
```

ex2 では、文字列と整数を意図的に加算する箇所を `mypy` がエラーとして報告します。
課題文では、`TypeError` を示すためにこの誤った操作を残すよう明記されています。
スクリプトの実行時には、この例外を捕捉します。

## 参考資料

- **42 Garden Guardian の課題文** — 各演習の要件と出力例。[PDF](../subjects/Python%20Module%2002.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用

Pythonの概念について説明してもらいました。
