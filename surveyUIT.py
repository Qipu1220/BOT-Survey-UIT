# -*- coding: utf-8 -*-
import sys
import os
import time
import datetime
import requests
import re
import random
from colored import fg, bg, attr

python_version = 2
if sys.hexversion >= 0x3000000:
    python_version = 3

if python_version == 3:
    raw_input = input

# hocluc = '' # Removed
tylethoigian = ''
chuandaura = ''
thangdiem = ''
start_thangdiem = ''
end_thangdiem = ''
ykien_hailong = ''
ykien_khonghailong = ''
ykien_dexuat = '' # Added

hl = ["", "Giỏi", "Khá", "Trung bình - Khá", "Trung bình", "Yếu"]
tytg = ["", "<50%", "50-80%", ">80%"]
cdr = ["", "Không biết chuẩn đầu ra là gì", "Dưới 50%", "Từ 50 đến dưới 70%", "Từ 70 đến dưới 90%", "Trên 90%"]


def banner():
    print("%s" % (fg('yellow')))
    print(r"""
                                  _    _ _____ _______ 
            v20.19.01.10         | |  | |_   _|__   __|
 ___ _   _ _ ____   _____ _   _  | |  | | | |    | |   
/ __| | | | '__\ \ / / _ \ | | | | |  | | | |    | |   
\__ \ |_| | |   \ V /  __/ |_| | | |__| |_| |_   | |   
|___/\__,_|_|    \_/ \___|\__, |  \____/|_____|  |_|   
                           __/ |                       
                          |___/    by Truoc Phan

----------------------------------------------------
  Facebook: https://www.facebook.com/TruocPT
  Twitter: https://twitter.com/TruocPhan
  Gmail: truocphan112017@gmail.com
  GitHub: https://github.com/TruocPhan
----------------------------------------------------
""")
    print("%s" % (attr('reset')))


def Setup_data():
    banner()
    print("%sPHẦN 2: THÔNG TIN CÁ NHÂN%s" % (fg('white'), attr('reset')))
    # Removed "Học lực" input section

    while True:
        global tylethoigian
        print("\n%sTỷ lệ thời gian Anh/Chị lên lớp đối với môn học này" % (fg('yellow')))
        print("[0] Ngẫu nhiên")
        print("[1] <50%")
        print("[2] 50-80%")
        print("[3] >80%")
        value = raw_input("%s>>> "  % (fg("white")))
        if value == '0':
            tylethoigian = 'A' + str(random.randint(1,3))
            break
        elif value == '1':
            tylethoigian = 'A1'
            break
        elif value == '2':
            tylethoigian = 'A2'
            break
        elif value == '3':
            tylethoigian = 'A3'
            break

    while True:
        global chuandaura
        print("\n%sAnh chị tự đánh giá đạt được bao nhiêu %s chuẩn đầu ra của môn học này:" % (fg('yellow'), "%"))
        print("[0] Ngẫu nhiên")
        print("[1] Không biết chuẩn đầu ra là gì")
        print("[2] Dưới 50%")
        print("[3] Từ 50 đến dưới 70%")
        print("[4] Từ 70 đến dưới 90%")
        print("[5] Trên 90%")
        value = raw_input("%s>>> " % (fg('white')))
        if value == '0':
            chuandaura = 'A' + str(random.randint(1,4))
            break
        elif value == '1':
            chuandaura = 'A1'
            break
        elif value == '2':
            chuandaura = 'A2'
            break
        elif value == '3':
            chuandaura = 'A3'
            break
        elif value == '4':
            chuandaura = 'A4'
            break
        elif value == '5':
            chuandaura = 'A5'
            break

    print("\n%sPHẦN 3: NHẬN XÉT VỀ HOẠT ĐỘNG GIẢNG DẠY CỦA GIẢNG VIÊN%s" % (fg('white'), attr('reset')))
    while True:
        global thangdiem
        global start_thangdiem
        global end_thangdiem
        value = raw_input("""%sNhận xét về hoạt động giảng dạy của giảng viên
[0] Tất cả câu hỏi đều cho thang điểm ngẫu nhiên
[1] Tất cả câu hỏi đều cho thang điểm 1
[2] Tất cả câu hỏi đều cho thang điểm 2
[3] Tất cả câu hỏi đều cho thang điểm 3
[4] Tất cả câu hỏi đều cho thang điểm 4
[5] Thang điểm ngẫu nhiên cho từng câu hỏi (thang điểm ngẫu nhiên trong khoảng từ 1 đến 4)
[6] Thang điểm ngẫu nhiên cho từng câu hỏi (thiết lập khoảng ngẫu nhiên cho thang điểm)%s
>>> """ % (fg('yellow'), fg('white')))
        if value == "0":
            thangdiem = "MH0" + str(random.randint(1,4))
            break
        elif value == "1":
            thangdiem = "MH01"
            break
        elif value == "2":
            thangdiem = "MH02"
            break
        elif value == "3":
            thangdiem = "MH03"
            break
        elif value == "4":
            thangdiem = "MH04"
            break
        elif value == "5":
            thangdiem = "random"
            start_thangdiem = 1
            end_thangdiem = 4
            break
        elif value == "6":
            thangdiem = "random"
            while True:
                start_thangdiem = raw_input("%sTừ (1-4): %s" % (fg('green'), attr('reset')))
                end_thangdiem = raw_input("%sĐến (1-4): %s" % (fg('green'), attr('reset')))
                if start_thangdiem.isdigit() and end_thangdiem.isdigit() and 1 <= int(start_thangdiem) <= 4 and 1 <= int(end_thangdiem) <= 4 and int(start_thangdiem) <= int(end_thangdiem):
                    start_thangdiem = int(start_thangdiem)
                    end_thangdiem = int(end_thangdiem)
                    break
                else:
                    print("%s[-] Khoảng thang điểm ngẫu nhiên không hợp lệ. Vui lòng nhập lại...%s" % (fg('red'), attr('reset')))
            break

    print("\n%sPHẦN 4: Ý KIẾN KHÁC%s" % (fg('white'), attr('reset')))
    global ykien_hailong
    global ykien_khonghailong
    global ykien_dexuat
    ykien_hailong = raw_input("""%s[+] Điều Anh/ Chị hài lòng nhất về hoạt động giảng dạy của GV (Nhấn Enter nếu không có ý kiến)
%s>>> """ % (fg('yellow'), fg('white')))
    ykien_khonghailong = raw_input("""%s[+] Điều Anh/ Chị không hài lòng nhất về hoạt động giảng dạy của GV (Nhấn Enter nếu không có ý kiến)
%s>>> """ % (fg('yellow'), fg('white')))
    ykien_dexuat = raw_input("""%s[+] Đề xuất của Anh/Chị để hoạt động giảng dạy của môn học này được tốt hơn (Nhấn Enter nếu không có ý kiến)
%s>>> """ % (fg('yellow'), fg('white')))



HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_value(text, name):
    # Try to find input/tag with name="name" and extract value
    # Case 1: name then value
    pattern1 = r"name=['\"]" + name + r"['\"].*?value=['\"](.*?)['\"]"
    match = re.search(pattern1, text, re.DOTALL | re.IGNORECASE)
    if match: return match.group(1)
    
    # Case 2: value then name (e.g. button)
    pattern2 = r"value=['\"](.*?)['\"].*?name=['\"]" + name + r"['\"]"
    match = re.search(pattern2, text, re.DOTALL | re.IGNORECASE)
    if match: return match.group(1)
    
    return None

def run(url):
    try:
        s = requests.Session()
        s.headers.update(HEADERS)
        print("\n%s[%s] %s%s%s" % (fg('yellow'), str(datetime.datetime.now()).split(".")[0], fg('blue'), url.strip(), attr('reset')))
        # time.sleep(2) # Reduced sleep
        req = s.get(url.strip())
        
        if req.status_code != 200:
            print("%s[-] Failed to fetch page. Status code: %s%s" % (fg('red'), req.status_code, attr('reset')))
            return

        surveyname_match = re.search(r"<p class=\"surveyname\">(.*)</p>", req.text)
        surveyname = surveyname_match.group(1) if surveyname_match else "Unknown Survey"
        
        # Giá trị các tham số cần post
        move = get_value(req.text, "move")
        move2 = get_value(req.text, "move2")
        sid = get_value(req.text, "sid")
        token = get_value(req.text, "token")
        lastgroupname = get_value(req.text, "lastgroupname")
        LEMpostKey = get_value(req.text, "LEMpostKey")
        thisstep = get_value(req.text, "thisstep") or "0" # Default to 0 if not found?
        
        # Check if critical values are missing
        if not all([move, sid, token, LEMpostKey]):
             print("%s[-] Failed to parse form data. Checking debug info...%s" % (fg('red'), attr('reset')))
             # Debug print
             # print(req.text[:500])
             raise Exception("Missing form data")

        print("%s--------------------------------------------------%s" % (fg('yellow'), attr('reset')))
        print ("%s%s%s" % (fg('white'), surveyname, attr('reset')))
        cookies = req.cookies

        _REQUEST(s, move, move2, sid, token, lastgroupname, LEMpostKey, thisstep, cookies)

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện, hoặc là token cung cấp không hợp lệ hoặc là đã được sử dụng. Vui lòng kiểm tra lại link [%s] Error: %s%s\n" % (fg('red'), url.strip(), str(e), attr('reset')))



def _REQUEST(s, move, move2, sid, token, lastgroupname, LEMpostKey, thisstep, cookies):
    data = {
        "move": move,
        "move2": move2,
        "sid": sid,
        "token": token,
        "lastgroupname": lastgroupname,
        "LEMpostKey": LEMpostKey,
        "thisstep": thisstep
    }
    try:
        time.sleep(2) # Optimized from 10
        req = s.post("https://survey.uit.edu.vn/index.php/survey/index", data=data, cookies=cookies)

        if python_version == 2:
            # Try new format first
            surveyinfo = re.findall(r"Môn học: (.*?)<br>Mã lớp: (.*?)<br>Giảng viên: (.*?)<br>", req.text.encode('utf8'))
            if not surveyinfo:
                # Try old format
                surveyinfo = re.findall("Khảo sát môn: (.*)<br>Mã lớp: (.*)<br>Tên giáo viên: (.*)<br>", req.text.encode('utf8'))
        elif python_version == 3:
            # Try new format first
            surveyinfo = re.findall(r"Môn học: (.*?)<br>Mã lớp: (.*?)<br>Giảng viên: (.*?)<br>", req.text)
            if not surveyinfo:
                # Try old format
                surveyinfo = re.findall("Khảo sát môn: (.*)<br>Mã lớp: (.*)<br>Tên giáo viên: (.*)<br>", req.text)

        if not surveyinfo:
             # Fallback: extract individually
             subj = re.search(r"(?:Môn học|Khảo sát môn):\s*(?:<strong>)?(.*?)(?:</strong>)?(?:<br>|</p>)", req.text)
             cls = re.search(r"Mã lớp:\s*(?:<strong>|&nbsp;)(.*?)(?:</strong>)?(?:<br>|</p>)", req.text)
             teacher = re.search(r"(?:Giảng viên|Tên giáo viên):\s*(?:<strong>|&nbsp;)(.*?)(?:</strong>)?(?:<br>|</p>)", req.text)
             if subj and cls and teacher:
                 surveyinfo = [(subj.group(1), cls.group(1), teacher.group(1))]

        if not surveyinfo:
            print("%s[-] Failed to identify survey info (Subject, Class, Teacher). HTML changed?%s" % (fg('red'), attr('reset')))
            # Dump info to help debug
            # print(req.text)
            raise Exception("Failed to parse survey info")

        print("%sKhảo sát môn: %s%s%s" % (fg('green'), fg('yellow'), surveyinfo[0][0], attr('reset')))
        print("%sMã lớp: %s%s%s" % (fg('green'), fg('yellow'), surveyinfo[0][1], attr('reset')))
        print("%sTên giáo viên: %s%s%s" % (fg('green'), fg('yellow'), surveyinfo[0][2], attr('reset')))

        # Giá trị các tham số cần post
        # Giá trị các tham số cần post
        move = get_value(req.text, "move")
        move2 = get_value(req.text, "move2")
        sid = get_value(req.text, "sid")
        token = get_value(req.text, "token")
        lastgroupname = get_value(req.text, "lastgroupname")
        LEMpostKey = get_value(req.text, "LEMpostKey")
        thisstep = get_value(req.text, "thisstep") or "0"

        PART_2(s, move, move2, sid, token, lastgroupname, LEMpostKey, thisstep, cookies)

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện, hoặc là token cung cấp không hợp lệ hoặc là đã được sử dụng. Vui lòng kiểm tra lại link Error: %s%s\n" % (fg('red'), str(e), attr('reset')))



def PART_2(s, move, move2, sid, token, lastgroupname, LEMpostKey, thisstep, cookies):
    headers = {
        "Referer": "https://survey.uit.edu.vn/index.php/survey/index"
    }
    data = {
        "move": move,
        "move2": move2,
        "sid": sid,
        "token": token,
        "lastgroupname": lastgroupname,
        "LEMpostKey": LEMpostKey,
        "thisstep": thisstep
    }

    try:
        print("\n%sPHẦN 2: THÔNG TIN CÁ NHÂN%s" % (fg('white'), attr('reset')))
        time.sleep(2) # Optimized from 10
        req = s.post("https://survey.uit.edu.vn/index.php/survey/index", data=data, cookies=cookies)
        questions = re.findall("<span class=\"asterisk\">\*</span><span class=\"qnumcode\">  </span>(.*)<br /><span class=\"questionhelp\"></span>", req.text)

        for i in range(len(questions)):
            if python_version == 2:
                if questions[i].encode('utf8') == "Xếp loại học lực trong học kỳ vừa qua?":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), hl[int(hocluc[1])].decode('UTF-8'), attr('reset')))
                elif questions[i].encode('utf8') == "Tỷ lệ thời gian Anh/Chị lên lớp đối với môn học này":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), tytg[int(tylethoigian[1])].decode('UTF-8'), attr('reset')))
                elif questions[i].encode('utf8') == "Anh chị tự đánh giá đạt được bao nhiêu % chuẩn đầu ra của môn học này:":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), cdr[int(chuandaura[1])].decode('UTF-8'), attr('reset')))

            elif python_version == 3:
                if questions[i] == "Xếp loại học lực trong học kỳ vừa qua?":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), hl[int(hocluc[1])], attr('reset')))
                elif questions[i] == "Tỷ lệ thời gian Anh/Chị lên lớp đối với môn học này":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), tytg[int(tylethoigian[1])], attr('reset')))
                elif questions[i] == "Anh chị tự đánh giá đạt được bao nhiêu % chuẩn đầu ra của môn học này:":
                    print("%s[+] %s %s%s[ %s ]%s\n" % (fg('green'), questions[i], fg('black'), bg('white'), cdr[int(chuandaura[1])], attr('reset')))


        # Giá trị các tham số cần post
        # Giá trị các tham số cần post
        fieldnames = get_value(req.text, "fieldnames")
        lastgroup = get_value(req.text, "lastgroup")
        # relevance is tricky, it's a list. 
        # Original: relevance = re.findall("<input type='hidden' id='relevance(.*)' name='relevance(.*)' value='(.*)'/>", req.text)
        relevance = re.findall(r"<input type='hidden' id='relevance(.*?)' name='relevance(.*?)' value='(.*?)'/>", req.text)
        
        move = get_value(req.text, "move")
        thisstep = get_value(req.text, "thisstep")
        sid = get_value(req.text, "sid")
        start_time = get_value(req.text, "start_time")
        LEMpostKey = get_value(req.text, "LEMpostKey")
        token = get_value(req.text, "token")

        if not fieldnames:
             raise Exception("Missing fieldnames")

        PART_3(s, fieldnames, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies)

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện... Error: %s%s\n" % (fg('red'), str(e), attr('reset')))


def PART_3(s, fieldnames, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies):
    headers = {
        "Referer": "https://survey.uit.edu.vn/index.php/survey/index"
    }
    data = {
        "fieldnames": fieldnames,
        "lastgroup": lastgroup,
        "move": move,
        "thisstep": thisstep,
        "sid": sid,
        "start_time": start_time,
        "LEMpostKey": LEMpostKey,
        "token": token
    }

    try:
        fields = fieldnames.split("|")
        # New format:
        # 0: Tỷ lệ thời gian
        # 1: Chuẩn đầu ra
        # (Hoc luc removed)
        
        for i, field in enumerate(fields):
            if i == 0:
                data[field] = tylethoigian
                data["java" + field] = tylethoigian
            elif i == 1:
                data[field] = chuandaura
                data["java" + field] = chuandaura
            else:
                # If there are more fields (unexpected), what to do?
                # Maybe empty? Or repeat logic?
                # For now, let's assume just these 2 as per user report.
                pass
                
        for i in relevance:
            data["relevance" + i[0]] = "1"

        time.sleep(2) # Optimized from 10
        req = s.post("https://survey.uit.edu.vn/index.php/survey/index", data=data, cookies=cookies)
        # Giá trị các tham số cần post
        # Giá trị các tham số cần post
        fieldnames = get_value(req.text, "fieldnames")
        lastgroup = get_value(req.text, "lastgroup")
        relevance = re.findall(r"<input type='hidden' id='relevance(.*?)' name='relevance(.*?)' value='(.*?)'/>", req.text)
        move = get_value(req.text, "move")
        thisstep = get_value(req.text, "thisstep")
        sid = get_value(req.text, "sid")
        start_time = get_value(req.text, "start_time")
        LEMpostKey = get_value(req.text, "LEMpostKey")
        token = get_value(req.text, "token")
        print("\n%sPHẦN 3: NHẬN XÉT VỀ HOẠT ĐỘNG GIẢNG DẠY CỦA GIẢNG VIÊN%s" % (fg('white'), attr('reset')))
        points = {}

        fields = fieldnames.split("|")
        for i, field in enumerate(fields):
            if thangdiem == "random":
                p = str(random.randint(start_thangdiem, end_thangdiem))
                points[field] = "MH0" + p
                print("%s[+] Question [%s]: %s%s[ %s ]%s" % (fg('green'), str(i+1), fg('black'), bg('white'), "Thang điểm: " + p, attr('reset')))
            else:
                points[field] = thangdiem
                print("%s[+] Question [%s]: %s%s[ %s ]%s" % (fg('green'), str(i+1), fg('black'), bg('white'), "Thang điểm: " + thangdiem[-1:], attr('reset')))

        PART_4(s, fieldnames, points, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies)

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện... Error: %s%s\n" % (fg('red'), str(e), attr('reset')))


def PART_4(s, fieldnames, points, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies):
    headers = {
        "Referer": "https://survey.uit.edu.vn/index.php/survey/index"
    }
    data = {
        "fieldnames": fieldnames,
        "lastgroup": lastgroup,
        "move": move,
        "thisstep": thisstep,
        "sid": sid,
        "start_time": start_time,
        "LEMpostKey": LEMpostKey,
        "token": token
    }

    try:
        for i in points:
            data[i] = points[i]
            # data["java" + i] = points[i] # Do we need this? Original code for part 4 set it.
            # Part 3 (submission of Part 2) set java fields.
            # Part 4 (submission of Part 3) in original code:
            # data[i] = points[i]
            # data["java" + i] = points[i] 
            # So yes, keep it.
            data["java" + i] = points[i]

        for i in relevance:
            data["relevance" + i[0]] = "1"

        time.sleep(2) # Optimized from 10
        req = s.post("https://survey.uit.edu.vn/index.php/survey/index", data=data, cookies=cookies)
        # Giá trị các tham số cần post
        # Giá trị các tham số cần post
        fieldnames = get_value(req.text, "fieldnames")
        lastgroup = get_value(req.text, "lastgroup")
        relevance = re.findall(r"<input type='hidden' id='relevance(.*?)' name='relevance(.*?)' value='(.*?)'/>", req.text)
        move = get_value(req.text, "move")
        thisstep = get_value(req.text, "thisstep")
        sid = get_value(req.text, "sid")
        start_time = get_value(req.text, "start_time")
        LEMpostKey = get_value(req.text, "LEMpostKey")
        token = get_value(req.text, "token")

        print("\n%sPHẦN 4: Ý KIẾN KHÁC%s" % (fg('white'), attr('reset')))
        print("%s[+] Điều Anh/ Chị hài lòng nhất về hoạt động giảng dạy của GV%s" % (fg('green'), attr('reset')))
        print("%s==> Ý kiến của bạn: %s%s\"%s\"%s" % (fg('white'), fg('black'), bg('white'), ykien_hailong, attr('reset')))
        print("\n%s[+] Điều Anh/ Chị không hài lòng nhất về hoạt động giảng dạy của GV%s" % (fg('green'), attr('reset')))
        print("%s==> Ý kiến của bạn: %s%s\"%s\"%s" % (fg('white'), fg('black'), bg('white'), ykien_khonghailong, attr('reset')))

        submit_form(s, fieldnames, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies)

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện... Error: %s%s\n" % (fg('red'), str(e), attr('reset')))


def submit_form(s, fieldnames, lastgroup, relevance, move, thisstep, sid, start_time, LEMpostKey, token, cookies):
    headers = {
        "Referer": "https://survey.uit.edu.vn/index.php/survey/index"
    }
    data = {
        "fieldnames": fieldnames,
        "lastgroup": lastgroup,
        "move": move,
        "thisstep": thisstep,
        "sid": sid,
        "start_time": start_time,
        "LEMpostKey": LEMpostKey,
        "token": token
    }
    
    try:
        fields = fieldnames.split("|")
        for i, field in enumerate(fields):
            if i == 0:
                data[field] = ykien_hailong
                print("%s[+] Hài lòng: %s" % (fg('green'), ykien_hailong or "(None)"))
            elif i == 1:
                data[field] = ykien_khonghailong
                print("%s[+] Không hài lòng: %s" % (fg('green'), ykien_khonghailong or "(None)"))
            elif i == 2:
                data[field] = ykien_dexuat
                print("%s[+] Đề xuất: %s" % (fg('green'), ykien_dexuat or "(None)"))
            else:
                data[field] = "" 
            
            # Some LimeSurvey versions require the 'java' prefixed field to indicate JS usage or similar validation
            # Safest is to just set it matching, or empty?
            # Looking at PART_3, it sets java+field = value.
            # Looking at previous submit_form, it didn't set java fields.
            # But let's check PART_4's output logic.
            # If the form has <input type="hidden" name="javaX" ...> we might need it.
            # To be safe, we can try setting it if we knew it exists.
            # For now, let's just ensure all 'data' fields are present.
            
        for i in relevance:
            data["relevance" + i[0]] = "1"

        time.sleep(2) # Optimized from 10
        req = s.post("https://survey.uit.edu.vn/index.php/survey/index", data=data, cookies=cookies)

        # Helper to check content
        content = req.text if python_version == 3 else req.text.encode('utf8')
        
        # Check for success message loosely
        if "HOÀN THÀNH KHẢO SÁT" in content:
            print("\n%s%s>>> HOÀN THÀNH KHẢO SÁT <<<%s" % (fg('white'), bg('yellow'), attr('reset')))
        else:
            # Check for alternative success indicators or just the end of survey
            # Sometimes it might just say "Cảm ơn" or similar?
            # For now, print failure but also debug info specifically to the user so they can report it
            print("\n%s>>> Quá trình khảo sát gặp lỗi. Vui lòng thử lại <<<%s" % (fg('red'), attr('reset')))
            print("Debugging Info: Title found: %s" % (re.findall(r"<title>(.*?)</title>", content) or ["No Title"]))
            # Optional: Print a snippet of the body to see what's wrong
            body_snippet = re.search(r"<body.*?>(.*?)</body>", content, re.DOTALL)
            if body_snippet:
                 print("Body snippet: " + body_snippet.group(1)[:200] + "...")

        print("%s--------------------------------------------------%s\n\n" % (fg('yellow'), attr('reset')))

    except Exception as e:
        print("%s[-] Link khảo sát đã được thực hiện... Error: %s%s\n\n" % (fg('red'), str(e), attr('reset')))


def main():
    if len(sys.argv) != 2:
        banner()
        exit("%sUsage: %spython %s [survey_file]%s\n\t[survey_file]: file chứa danh sách các link cần khảo sát\n" % (fg('white'), fg('yellow'), sys.argv[0], attr('reset')))
    # Kiểm tra file danh sách link khảo sát có tồn tại không
    if os.path.isfile(sys.argv[1]) == False:
        banner()
        exit("%sUsage: %spython %s [survey_file]%s\n\t[survey_file]: file chứa danh sách các link cần khảo sát\n" % (fg('white'), fg('yellow'), sys.argv[0], attr('reset')))

    Setup_data()
    # Clear screen - compatible with both Windows and Unix-like systems
    os.system("cls" if os.name == "nt" else "clear")
    banner()
    survey_file = sys.argv[1]
    f = open(survey_file, "r")
    for url in f:
        run(url.split("\n")[0])


if __name__ == "__main__":
    main()