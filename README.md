# Py Playfair 

A web-based implementation of the classic **Playfair Cipher** encryption algorithm, built with Python and Flask. This tool allows you to encrypt and decrypt messages using a keyword-based 5x5 matrix.

## Project Description

The Playfair Cipher is a manual symmetric encryption technique and was the first literal digram substitution cipher. The scheme matches pairs of letters (digraphs) and swaps them based on their position in a 5x5 key matrix.

This project provides a clean web interface to:
1.  **Generate a Key Matrix**: Visualizes the 5x5 grid based on your input keyword.
2.  **Encrypt Text**: Converts plaintext into ciphertext, showing the digraph pairs and processing steps.
3.  **Decrypt Text**: Reverts ciphertext back to the original message.

*Created by Laith Alferjani for Information Security Course.*

## Features

*   **Key Matrix Visualization**: Automatically handles 'J' to 'I' conversion and duplicate removal.
*   **Step-by-Step Breakdown**: Shows how text is split into digraphs and how each pair is transformed.
*   **Input Validation**: Handles standard alphabet characters and automatically formats input.

## Installation

Follow these steps to set up the project locally:

1.  **Clone or Download the Project**:
    Ensure you have the project files in a directory (e.g., `py_playfair`).

2.  **Set up a Virtual Environment (Recommended)**:
    It's best practice to use a virtual environment to manage dependencies.
    ```bash
    # Create a virtual environment
    python3 -m venv venv

    # Activate the virtual environment
    # On macOS/Linux:
    source venv/bin/activate
    # On Windows:
    # venv\Scripts\activate
    ```

3.  **Install Dependencies**:
    Install the required Python packages using `pip`.
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the Application**:
    Start the Flask development server.
    ```bash
    python3 app.py
    ```

2.  **Access the Web Interface**:
    Open your web browser and navigate to:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)

3.  **Encrypt/Decrypt**:
    *   Enter a **Keyword** (e.g., "SECRET").
    *   Enter the **Text** you want to process.
    *   Select **Encrypt** or **Decrypt**.
    *   Click the **Submit** button to see the results, including the generated matrix and letter pairs.
