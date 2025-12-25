from PIL import Image
import os

def convert_image(input_path, output_format):
    try:
        img = Image.open(input_path)
        filename = os.path.splitext(input_path)[0]
        output_path = f"{filename}.{output_format.lower()}"
        if output_format.lower() in ['jpg', 'jpeg']:
            if img.mode in ('RGBA', 'LA') or (img.mode == 'P' and 'transparency' in img.info):

                background = Image.new('RGB', img.size, (255, 255, 255))

                background.paste(img, mask=img.split()[3] if len(img.split()) == 4 else None)
                img = background
            else:

                img = img.convert("RGB")
        img.save(output_path, quality=95, optimize=True)
        print(f"✅ Đã convert: {output_path}")

    except Exception as e:
        print(f"❌ Lỗi file {input_path}: {e}")


if __name__ == "__main__":
    while True: 
        url = input("Nhập link ảnh: ")
        option = ["jpg", "png", "webp"]
        pickedOpt = int(input("Nhập lựa chọn: "))
        convert_image(url, option[pickedOpt])
        print("Nhấn Enter để tiếp tục, hoặc nhập 'q' để thoát.")
        if input() == 'q':
            break