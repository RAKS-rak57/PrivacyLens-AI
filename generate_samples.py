import os
from PIL import Image, ExifTags
from fractions import Fraction
import numpy as np

def create_sample_images():
    os.makedirs('static/img', exist_ok=True)
    
    # Sample 1: Smartphone Photo with NYC GPS
    arr1 = np.zeros((480, 640, 3), dtype=np.uint8)
    for y in range(480):
        for x in range(640):
            arr1[y, x] = [int(18 + 35 * (y / 480)), int(22 + 25 * (x / 640)), int(38 + 45 * ((x+y) / 1120))]
    img1 = Image.fromarray(arr1)

    exif1 = img1.getexif()
    exif1[0x010F] = "Apple"
    exif1[0x0110] = "iPhone 15 Pro Max"
    exif1[0x0131] = "iOS 17.5.1 Camera Engine"
    exif1[0x0132] = "2026:10:14 19:42:10"
    exif1[0x013B] = "Agent Vance (Classified Facility)"
    
    gps_data = exif1.get_ifd(ExifTags.IFD.GPSInfo)
    gps_data[1] = 'N'
    gps_data[2] = (Fraction(40, 1), Fraction(45, 1), Fraction(288, 10))
    gps_data[3] = 'W'
    gps_data[4] = (Fraction(73, 1), Fraction(59, 1), Fraction(114, 10))
    gps_data[5] = 0
    gps_data[6] = Fraction(15, 1)

    path1 = os.path.join('static', 'img', 'sample_high_risk.jpg')
    img1.save(path1, 'JPEG', exif=exif1, quality=95)
    print(f"Created {path1}")

    # Sample 2: Corporate Asset in London
    arr2 = np.zeros((480, 640, 3), dtype=np.uint8)
    for y in range(480):
        for x in range(640):
            arr2[y, x] = [int(12 + 20 * (x / 640)), int(20 + 35 * (y / 480)), int(35 + 20 * ((x+y) / 1120))]
    img2 = Image.fromarray(arr2)
    exif2 = img2.getexif()
    exif2[0x010F] = "Sony"
    exif2[0x0110] = "ILCE-7RM5 (Alpha 7R V)"
    exif2[0x0131] = "Sony Firmware v2.02"
    exif2[0x0132] = "2026:11:02 14:15:33"
    exif2[0x013B] = "CSO Media Directorate"
    
    gps_data2 = exif2.get_ifd(ExifTags.IFD.GPSInfo)
    gps_data2[1] = 'N'
    gps_data2[2] = (Fraction(51, 1), Fraction(30, 1), Fraction(266, 10))
    gps_data2[3] = 'W'
    gps_data2[4] = (Fraction(0, 1), Fraction(7, 1), Fraction(400, 10))

    path2 = os.path.join('static', 'img', 'sample_corporate.jpg')
    img2.save(path2, 'JPEG', exif=exif2, quality=95)
    print(f"Created {path2}")

if __name__ == '__main__':
    create_sample_images()
