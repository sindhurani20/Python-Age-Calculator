
import qrcode
from qrcode.constants import (
    ERROR_CORRECT_L,
    ERROR_CORRECT_M,
    ERROR_CORRECT_Q,
    ERROR_CORRECT_H
)
from PIL import ImageColor

print("====== QR CODE GENERATOR ======")

# Select QR code type
print("\n1. Text")
print("2. Website URL")
print("3. Wi-Fi Credentials")
print("4. Contact Details (vCard)")

choice = input("\nSelect QR code type: ")

data = ""

# Generate QR content
if choice == "1":
    data = input("Enter your text: ")

elif choice == "2":
    data = input("Enter website URL: ")

    if not data.startswith(("http://", "https://")):
        data = "https://" + data

elif choice == "3":
    ssid = input("Enter Wi-Fi name: ")
    password = input("Enter Wi-Fi password: ")

    security = input("Security type (WPA/WEP/nopass): ").upper()

    def escape_wifi(value):
        for char in ["\\", ";", ",", ":", '"']:
            value = value.replace(char, "\\" + char)
        return value

    data = (
        f"WIFI:T:{security};"
        f"S:{escape_wifi(ssid)};"
        f"P:{escape_wifi(password)};;"
    )

elif choice == "4":
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email address: ")
    organization = input("Enter organization: ")

    data = f"""BEGIN:VCARD
VERSION:3.0
FN:{name}
TEL:{phone}
EMAIL:{email}
ORG:{organization}
END:VCARD"""

else:
    print("Invalid choice!")

# Continue if valid data is entered
if data:

    if not data.strip():
        print("Input cannot be empty!")

    else:
        # Select QR code color
        fill_color = input(
            "\nEnter QR code color (example: black or blue): "
        )

        back_color = input(
            "Enter background color (example: white): "
        )

        # Validate colors
        try:
            ImageColor.getrgb(fill_color)
            ImageColor.getrgb(back_color)

            # Border thickness
            border = int(input("Enter border thickness (0-20): "))

            if border < 0 or border > 20:
                print("Border must be between 0 and 20!")

            else:
                # Error correction levels
                print("\nError Correction Levels:")
                print("1. L - 7%")
                print("2. M - 15%")
                print("3. Q - 25%")
                print("4. H - 30%")

                level = input("Select error correction level: ")

                error_levels = {
                    "1": ERROR_CORRECT_L,
                    "2": ERROR_CORRECT_M,
                    "3": ERROR_CORRECT_Q,
                    "4": ERROR_CORRECT_H
                }

                if level not in error_levels:
                    print("Invalid error correction level!")

                else:
                    # Create QR code
                    qr = qrcode.QRCode(
                        version=None,
                        error_correction=error_levels[level],
                        box_size=10,
                        border=border
                    )

                    qr.add_data(data)
                    qr.make(fit=True)

                    # Generate image
                    image = qr.make_image(
                        fill_color=fill_color,
                        back_color=back_color
                    )

                    # Select image format
                    print("\n1. PNG")
                    print("2. JPEG")

                    image_format = input("Select image format: ")

                    if image_format == "1":
                        filename = input(
                            "Enter file name (without extension): "
                        )
                        filename = filename + ".png"

                        image.save(filename)

                    elif image_format == "2":
                        filename = input(
                            "Enter file name (without extension): "
                        )
                        filename = filename + ".jpg"

                        image.convert("RGB").save(
                            filename,
                            format="JPEG"
                        )

                    else:
                        print("Invalid image format!")
                        filename = ""

                    if filename:
                        print("\nQR code generated successfully!")
                        print("Saved as:", filename)

        except ValueError:
            print("Invalid input! Please enter valid border thickness.")

        except Exception as error:
            print("Something went wrong:", error)
