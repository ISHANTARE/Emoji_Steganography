def byte_to_tag(byte):
    """Convert a byte (0–127) into a Unicode tag character."""
    if 0 <= byte <= 127:
        return chr(0xE0000 + byte)
    else:
        raise ValueError("Only ASCII characters (0–127) supported for now.")

#Convert Unicode tag character back into a byte.
def tag_to_byte(ch):
    code = ord(ch)
    if 0xE0000 <= code <= 0xE007F:
        return code - 0xE0000
    else:
        raise ValueError("Invalid tag character detected.")


def encode_message(base_emoji, message):
    """
    Encode a text message inside a single emoji.
    Adds zero-width joiner + tag characters (invisible).
    """
    encoded = base_emoji + "\u200D"  # zero-width joiner
    for byte in message.encode("ascii", errors="ignore"):
        encoded += byte_to_tag(byte)
    return encoded


def decode_message(encoded_emoji):
    """
    Decode a hidden message from an emoji.
    Extracts tag characters and converts them back to text.
    """
    # Find all tag characters after the first emoji
    tags = [ch for ch in encoded_emoji if 0xE0000 <= ord(ch) <= 0xE007F]
    bytes_out = bytearray()
    for ch in tags:
        bytes_out.append(tag_to_byte(ch))
    try:
        return bytes_out.decode("ascii")
    except UnicodeDecodeError:
        return bytes_out.decode("utf-8", errors="ignore")


# ========== Simple Terminal Interface ==========
if __name__ == "__main__":
    print("Emoji Steganography Tool — Invisible Tag Character Method")
    print("1. Encode message")
    print("2. Decode message")
    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        emoji = input("Enter base emoji: ").strip()
        text = input("Enter message to hide: ").strip()
        result = encode_message(emoji, text)
        print("\nEncoded Emoji:")
        print(result)
        print("\n(Copy and send this — looks normal but contains hidden data!)")

    elif choice == "2":
        encoded = input("Paste encoded emoji here: ").strip()
        decoded = decode_message(encoded)
        print("\nDecoded Message:")
        print(decoded)

    else:
        print("Invalid choice.")
