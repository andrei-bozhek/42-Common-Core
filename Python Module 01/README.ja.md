*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 01 — Code Cultivation

## 概要

Code Cultivation は、コミュニティ菜園を題材に Python のオブジェクト指向プログラミングを学ぶ課題です。
7 つの演習を通じて、植物の登録から、成長のシミュレーション、カプセル化、継承、植物ごとの統計までを扱います。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_garden_intro.py`](ex0/ft_garden_intro.py) | スクリプトを直接実行すると、植物の名前、高さ、日齢を表示します。 |
| ex1 | [`ft_garden_data.py`](ex1/ft_garden_data.py) | 共通の `Plant` クラスで 3 種類の植物を表し、`show()` で情報を表示します。 |
| ex2 | [`ft_plant_growth.py`](ex2/ft_plant_growth.py) | 7 日間の成長と日齢の変化をシミュレーションし、高さがどれだけ増えたかを表示します。 |
| ex3 | [`ft_plant_factory.py`](ex3/ft_plant_factory.py) | 5 種類の植物をそれぞれの初期値で作成し、情報を表示します。 |
| ex4 | [`ft_garden_security.py`](ex4/ft_garden_security.py) | ゲッターとセッターで高さと日齢を管理し、負の値を拒否します。 |
| ex5 | [`ft_plant_types.py`](ex5/ft_plant_types.py) | `Plant` を継承し、花を咲かせる草花、日陰を作る木、成長に伴って栄養価が上がる野菜を実装します。 |
| ex6 | [`ft_garden_analytics.py`](ex6/ft_garden_analytics.py) | 植物ごとのメソッドの呼び出し回数を記録し、開花後の種の数の表示、日齢が 1 年を超えたかの判定、名前が未定の植物の作成を行います。 |

## 使用方法

Python 3.10 以降を使用します。リポジトリのルートからモジュールのディレクトリへ移動し、
試したい演習のスクリプトを直接実行します。

```sh
cd "Python Module 01"
python3 ex6/ft_garden_analytics.py
```

モジュールのディレクトリで、全 7 演習を順に実行するには次のコマンドを使います。

```sh
for script in ex[0-6]/ft_*.py; do
    python3 "$script" || break
done
```

### コードの確認

`flake8` と `mypy` をインストールした環境で、モジュールのディレクトリから実行します。

```sh
flake8 ex[0-6]/ft_*.py
mypy --disallow-untyped-defs ex[0-6]/ft_*.py
```

## 参考資料

- **42 Code Cultivation の課題文** — 各演習の要件と出力例。[PDF](../subjects/Python%20Module%2001.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用

Pythonの概念について説明してもらいました。
