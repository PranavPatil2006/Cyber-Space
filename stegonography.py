from codecs import encode
import sys, cv2
arg1msg = sys.argv[1]
arg2img = sys.argv[2]
arg3ende = sys.argv[3]

### Syntax: py steganography-en.py <message_file_name> <image_file_name> <encode/decode>


def msg_to_bin(m):
    b_msg = ""
    with open(arg1msg, "r") as msg:
        data = msg.read()
        data = data.replace(' ', '_')
        data = data.replace('\n', '_') 
        for i in data:
            b_msg += bin(ord(i))[2:]
    print('.')
    return encode(b_msg, arg2img)

def encode(b_msg, arg2img):
    img = cv2.imread(arg2img)
    for i in range(len(img)):
        for j in range(len(img[i])):
            for k in range(len(img[i][j])):
                if b_msg != "":
                    img[i][j][k] = int(str(bin(img[i][j][k])[2:-1]) + b_msg[0], 2)
                    b_msg = b_msg[1:]
                else:
                    cv2.imwrite("en-image.png", img)
                    return "encode complete -->", "en-image.png"
            

def write_to_file(msg):
    with open("outf.txt", "w") as msg_file:
        msg_file.write(msg)
    return "decode complete -->", "outf.txt"

def decode(l,m):
    img = cv2.imread(m)
    msg = ""
    co = ''
    for i in range(len(img)):
        for j in range(len(img[i])):
            for k in range(len(img[i][j])):
                co += bin(img[i][j][k])[-1]
                if len(co) == 7:
                    if co == '1000000':
                        return write_to_file(msg)
                    msg += chr(int(co,2))
                    co = ''
                    


if arg3ende == "en":
    print(msg_to_bin(arg1msg))
elif arg3ende == "de":
    print(decode(arg1msg,arg2img))
