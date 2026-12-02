# 06 · Strings, Unicode, bytes, and parsing


Cross the text/bytes boundary explicitly and choose a numeric grammar.

## How it works

A Python `str` is Unicode text and `bytes` is a sequence of octets. Use `.encode('utf-8')` to obtain bytes and `.decode('utf-8')` to interpret them. Indexing a Unicode string yields a code point as a one-character string. Human-perceived characters can contain multiple code points.

`int` accepts forms such as surrounding whitespace, a sign, and some underscores. If an input protocol needs ASCII digits only, validate with a full-match grammar before conversion. Decide how to handle invalid encodings.

## Run the example

[Source file](../examples/06.py)

```sh
python examples/06.py
```


```python
if __name__ == "__main__":
    text = "A\u00e9"
    encoded = text.encode("utf-8")
    print(len(text), len(encoded))
```


### Expected output

```text
2 3
```


## Trace the result

`é` is one code point but requires two UTF-8 bytes. Adding `A` gives two code points and three UTF-8 bytes overall.

## A mistake to debug

Comparing text and bytes directly gives different semantics and mixing them in operations such as concatenation raises a type error. Decode at the boundary once.

## Try it

Test a combining accent and compare raw equality with NFC normalization using `unicodedata`.

[Practice problem P06](../practice/questions.md#p06)
