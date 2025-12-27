from flask import Flask, render_template, request, redirect, url_for
import string

app = Flask(__name__)


# -------------------------
# Playfair core (classic)
# created by Laith Alferjani 419 for information security course
# -------------------------
def create_key_matrix(keyword: str):
    keyword = keyword.upper().replace("J", "I")
    matrix = []
    used = set()

    # Add keyword letters (ignoring duplicates)
    for ch in keyword:
        if ch in string.ascii_uppercase:
            if ch == "J":
                ch = "I"
            if ch not in used:
                matrix.append(ch)
                used.add(ch)

    # Add remaining alphabet letters (skip J)
    for ch in string.ascii_uppercase:
        if ch == "J":
            continue
        if ch not in used:
            matrix.append(ch)
            used.add(ch)

    # Convert to 5x5
    key_matrix = [matrix[i:i+5] for i in range(0, 25, 5)]
    return key_matrix


def find_pos(matrix, letter):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == letter:
                return r, c
    return None


def prepare_text(text: str):
    text = text.upper().replace("J", "I")
    cleaned = [ch for ch in text if ch in string.ascii_uppercase]

    digraphs = []
    i = 0
    while i < len(cleaned):
        a = cleaned[i]
        if i + 1 < len(cleaned):
            b = cleaned[i + 1]
            if a == b:  # identical pair -> insert filler X
                digraphs.append((a, "X"))
                i += 1
            else:
                digraphs.append((a, b))
                i += 2
        else:
            digraphs.append((a, "X"))
            i += 1

    return digraphs


def encrypt_pair(a, b, matrix):
    r1, c1 = find_pos(matrix, a)
    r2, c2 = find_pos(matrix, b)

    if r1 == r2:  # same row -> right
        return matrix[r1][(c1 + 1) % 5], matrix[r2][(c2 + 1) % 5]
    if c1 == c2:  # same col -> down
        return matrix[(r1 + 1) % 5][c1], matrix[(r2 + 1) % 5][c2]
    # rectangle -> swap columns
    return matrix[r1][c2], matrix[r2][c1]


def decrypt_pair(a, b, matrix):
    r1, c1 = find_pos(matrix, a)
    r2, c2 = find_pos(matrix, b)

    if r1 == r2:  # same row -> left
        return matrix[r1][(c1 - 1) % 5], matrix[r2][(c2 - 1) % 5]
    if c1 == c2:  # same col -> up
        return matrix[(r1 - 1) % 5][c1], matrix[(r2 - 1) % 5][c2]
    # rectangle -> swap columns
    return matrix[r1][c2], matrix[r2][c1]


def encrypt_text(plaintext: str, keyword: str):
    matrix = create_key_matrix(keyword)
    digraphs = prepare_text(plaintext)
    ciphertext = ""
    cipher_pairs = []
    for a, b in digraphs:
        x, y = encrypt_pair(a, b, matrix)
        cipher_pairs.append((x, y))
        ciphertext += x + y
    return ciphertext, matrix, digraphs, cipher_pairs


def decrypt_text(ciphertext: str, keyword: str):
    matrix = create_key_matrix(keyword)
    # sanitize ciphertext: uppercase, replace J with I (although classic ciphertext won't have J)
    text = ciphertext.upper().replace("J", "I")
    # keep only A-Z
    filtered = [ch for ch in text if ch in string.ascii_uppercase]
    if len(filtered) % 2 != 0:
        # not even — cannot process
        raise ValueError("Ciphertext length (A-Z only) must be even.")
    pairs = [(filtered[i], filtered[i+1]) for i in range(0, len(filtered), 2)]
    plaintext = ""
    plain_pairs = []
    for a, b in pairs:
        x, y = decrypt_pair(a, b, matrix)
        plain_pairs.append((x, y))
        plaintext += x + y
    # Optionally: remove filler X inserted during encryption, but be careful in ambiguous cases.
    # We'll return the raw plaintext with Xs so user can decide how to treat them.
    return plaintext, matrix, pairs, plain_pairs


# -------------------------
# Flask routes
# -------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        keyword = request.form.get("keyword", "").strip()
        mode = request.form.get("mode", "encrypt")
        text = request.form.get("text", "").strip()

        if not keyword or not text:
            return render_template("index.html", error="Please provide both keyword and text.", keyword=keyword, text=text)

        try:
            if mode == "encrypt":
                ciphertext, matrix, digraphs, cipher_pairs = encrypt_text(text, keyword)
                return render_template("result.html",
                                       mode="encrypt",
                                       keyword=keyword,
                                       matrix=matrix,
                                       input_text=text,
                                       digraphs=digraphs,
                                       pairs=cipher_pairs,
                                       output_text=ciphertext)
            else:
                plaintext, matrix, pairs, plain_pairs = decrypt_text(text, keyword)
                return render_template("result.html",
                                       mode="decrypt",
                                       keyword=keyword,
                                       matrix=matrix,
                                       input_text=text,
                                       digraphs=pairs,
                                       pairs=plain_pairs,
                                       output_text=plaintext)
        except Exception as e:
            return render_template("index.html", error=str(e), keyword=keyword, text=text)

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
