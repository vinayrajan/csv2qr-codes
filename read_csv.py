from prettytable import PrettyTable
from datetime import datetime

import csv
import qrcode
import os
import time


def generate_qr_codes_from_csv(csv_file_path, html_file_path, output_directory="qr_codes"):
    """
    Reads data from a CSV file and generates QR codes for each row.

    Args:
        csv_file_path (str): The path to the input CSV file.
        output_directory (str): The directory to save the generated QR code images.
    """
    if not os.path.exists(output_directory):
        os.makedirs(output_directory)

    # html output
    myfile = open(html_file_path, 'w')
    header_line = "<!DOCTYPE html><html lang='en'><meta charset='UTF-8' /><head><style>html {background: #f0ebdc;}body {font-family: 'Lato', Calibri, Arial, sans-serif;background: #ddd;font-weight: 300;font-size: 15px;color: #333;-webkit-font-smoothing: antialiased;overflow-y: scroll;overflow-x: hidden;}div.gallery {display: flex;flex-wrap: wrap;justify-content: flex-start;}div.gallery-item {margin: 10px;padding: 10px;border: 1px solid #ccc;width: 150px;}div.gallery-item:hover {border: 1px solid #777;}div.gallery-item img {width: 150px;height: auto;}div.gallery-item div.desc {padding: 10px;text-align: center;}img.qrcodec {width: 150px;height: 150px;padding: 2;margin: 2;}h2 {margin: 0px;padding: 10px;color: skyblue;font-weight: normal;font-size: 30px;line-height: 40px;font-family: 'Orienta', sans-serif;display: block;}hr {border: 1px;padding: 1px;background-color: skyblue;}</style></head><body>  <h2>Gallery</h2><hr><div class='gallery'><!-- generated content -->"
    myfile.write("%s\n" % header_line)
    # html output

    with open(csv_file_path, mode='r', encoding='utf-8') as file:
        # Use DictReader for easier access by column name
        csv_reader = csv.DictReader(file)

        for i, row in enumerate(csv_reader):
            # Combine relevant data from the row into a single string for the QR code
            # You can customize this to include specific columns or format the data as needed
            qr_data = ", ".join(
                [f"{key}: {value}" for key, value in row.items()])

            # Generate the QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            qr.add_data(qr_data)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")

            # Define the output filename for the QR code
            # Using a unique identifier like an index or a specific column value
            # Use 'Name' if available, otherwise use index
            filename = f"{row.get('id', f'qr_code_{i+1}')}.png"
            output_path = os.path.join(output_directory, filename)

            # Save the QR code image
            img.save(output_path)
            print(
                f"Generated QR code for '{qr_data}' and saved as '{output_path}'")

            # html write
            gallery_line = "<div class='gallery-item'><a target='_blank' href='" + \
                row.get('url') + "'><img src='"+output_directory+"/"+filename+"' alt='"+row.get(
                    'title')+"' class='qrcode'></a> <div class='desc'>"+row.get('title')+"</div> </div>"
            myfile.write("%s\n" % gallery_line)

    footer_line = "<!-- generated content --> </div></body></html>"
    myfile.write("%s\n" % footer_line)


if __name__ == "__main__":

    csv_file = './urls.csv'
    now = datetime.now()
    formatted_date = now.strftime("%Y%m%d%H%M%S")
    html_file_path = 'temp_'+formatted_date+'.html'
    output_directory = "qr_codes"
    start_time = time.time()

    print(f"!! Started !! \n")
    generate_qr_codes_from_csv(csv_file, html_file_path, output_directory)
    print(f"!! Completed !!")
    print(f"output saved in - " + html_file_path)
    print(f"took %.2f seconds " % (time.time() - start_time))
