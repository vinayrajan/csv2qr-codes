# csv2qr-codes
Python code to convert a basic id,title,url csv to qrcodes.

```
This python code reads the csv[urls.csv] for id, title, url and converts the url to qr code. 
Every qrcode is 400x400px png image. The qr codes are saved in the qr_codes folder. 
The output is saved in a temp html file, the htmloutput is a gallery.

Sample CSV source
https://www.datablist.com/learn/csv/download-sample-csv-files#customers-dataset
```

## Requirements
```
prettytable 3.17.0
qrcode 8.2
```

## Usage 
    >pip install -r requirements.txt
    >python read_csv.py

## Output
    ....
    Generated QR code for 'id: 1000, title: Durham LLC, url: https://www.@@@.com/' and saved as 'qr_codes\qr_code_1000.png'
    
    !! Completed !!
    output saved in - temp_20251118135031.html
    took 6.51 seconds