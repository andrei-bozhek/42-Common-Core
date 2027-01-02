*This project has been created as part of the 42 curriculum by abozhek.*

[English](README.md) | 日本語

# Python Module 04 — Data Archivist

## 概要

テキストファイルの入出力、標準ストリーム（`stdin`、`stdout`、`stderr`）、コンテキストマネージャー、例外処理。

## 演習

| 演習 | ソースコード | 内容 |
| --- | --- | --- |
| ex0 | [`ft_ancient_text.py`](ex0/ft_ancient_text.py) | テキストファイルを開き、内容を読み取って明示的に閉じます。 |
| ex1 | [`ft_archive_creation.py`](ex1/ft_archive_creation.py) | 各行の末尾に `#` を追加し、結果をファイルに書き込みます。 |
| ex2 | [`ft_stream_management.py`](ex2/ft_stream_management.py) | 入力、出力、エラー出力にそれぞれ `sys.stdin`、`sys.stdout`、`sys.stderr` を使います。 |
| ex3 | [`ft_vault_security.py`](ex3/ft_vault_security.py) | `with` でファイルを管理し、`OSError` と `UnicodeError` を処理します。 |

## 使用方法

スクリプトを実行するディレクトリにサンプルファイルを作成します。

```sh
cat > ancient_fragment.txt <<'EOF'
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
EOF
```

Python 3.10 以降で、モジュールのルートから演習を個別に実行します。

```sh
python3 ex0/ft_ancient_text.py ancient_fragment.txt
python3 ex1/ft_archive_creation.py ancient_fragment.txt
python3 ex2/ft_stream_management.py ancient_fragment.txt
python3 ex3/ft_vault_security.py
```

各演習は次の方法でも直接実行できます。

```sh
chmod +x ex0/ft_ancient_text.py
./ex0/ft_ancient_text.py ancient_fragment.txt
```

### コードの確認

モジュールのルートで実行します。

```sh
flake8 .
mypy .
```

## 参考資料

- [42 — Data Archivist (課題文, PDF)](../subjects/Python%20Module%2004.pdf)
- **GeeksforGeeks** — Python のオブジェクト指向などを扱うプログラミング解説とコード例。[GeeksforGeeks（英語）](https://www.geeksforgeeks.org/)
- **W3Schools** — クラスや継承をコード例で学べる Python チュートリアル。[Python チュートリアル（英語）](https://www.w3schools.com/python/)

### AI の利用
