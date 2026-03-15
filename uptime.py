import requests
import time
import os

# Định nghĩa mã màu ANSI
class Colors:
    RED = '\033[1;31m'
    GREEN = '\033[1;32m'
    YELLOW = '\033[0;93m'
    BLUE = '\033[1;34m'
    MAGENTA = '\033[1;35m'
    CYAN = '\033[1;36m'
    WHITE = '\033[1;37m'
    GRAY = '\033[1;30m'
    RESET = '\033[0m'

def clear_screen():
    """Xóa màn hình terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def display_logo():
    """Hiển thị logo"""
    logo = f"""
{Colors.RED} _______ ____   ____  _        _    _ _____ _______ _____ __  __ ______ 
{Colors.RED} |__   __/ __ \\ / __ \\| |      | |  | |  __ \\__   __|_   _|  \\/  |  ____|
{Colors.RED}    | | | |  | | |  | | |      | |  | | |__) | | |    | | | \\  / | |__   
{Colors.RED}    | | | |  | | |  | | |      | |  | |  ___/  | |    | | | |\\/| |  __|  
{Colors.RED}    | | | |__| | |__| | |____  | |__| | |      | |   _| |_| |  | | |____ 
{Colors.RED}    |_|  \\____/ \\____/|______|  \\____/|_|      |_|  |_____|_|  |_|______|

    {Colors.WHITE}Gạch card, mua card lên website Cardgiare.com để ủng hộ tác giả
    {Colors.RESET}
    """
    print(logo)

def fetch_url(url):
    """
    Truy cập URL và xử lý kết quả
    
    Args:
        url (str): URL cần truy cập
    """
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print(f"{Colors.GREEN}✓ Thành công khi truy cập vào: {url}{Colors.RESET}")
        return True
    except requests.HTTPError as http_err:
        print(f"{Colors.RED}✗ Lỗi HTTP khi truy cập {url}: {http_err}{Colors.RESET}")
        return False
    except requests.Timeout:
        print(f"{Colors.YELLOW}⚠ Timeout khi truy cập {url}{Colors.RESET}")
        return False
    except requests.RequestException as err:
        print(f"{Colors.RED}✗ Lỗi khi truy cập {url}: {err}{Colors.RESET}")
        return False

def get_user_input():
    """Lấy thông tin đầu vào từ người dùng"""
    print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
    
    # Nhập số lượng URL
    while True:
        try:
            n = int(input(f"{Colors.CYAN}Nhập số lượng link bot cần treo: {Colors.RESET}"))
            if n > 0:
                break
            else:
                print(f"{Colors.RED}Số lượng phải lớn hơn 0!{Colors.RESET}")
        except ValueError:
            print(f"{Colors.RED}Vui lòng nhập số hợp lệ!{Colors.RESET}")
    
    # Nhập các URL
    urls = []
    for i in range(n):
        while True:
            url = input(f"{Colors.CYAN}Nhập link thứ {i + 1}: {Colors.RESET}").strip()
            if url:
                # Thêm http:// nếu không có scheme
                if not url.startswith(('http://', 'https://')):
                    url = 'http://' + url
                urls.append(url)
                break
            else:
                print(f"{Colors.RED}URL không được để trống!{Colors.RESET}")
    
    # Nhập khoảng thời gian
    while True:
        try:
            interval = int(input(f"{Colors.CYAN}Nhập khoảng thời gian (giây): {Colors.RESET}"))
            if interval > 0:
                break
            else:
                print(f"{Colors.RED}Khoảng thời gian phải lớn hơn 0!{Colors.RESET}")
        except ValueError:
            print(f"{Colors.RED}Vui lòng nhập số hợp lệ!{Colors.RESET}")
    
    return urls, interval

def main():
    """Hàm chính của chương trình"""
    clear_screen()
    display_logo()
    
    # Lấy thông tin từ người dùng
    urls, interval = get_user_input()
    
    print(f"\n{Colors.GREEN}✓ Đã cài đặt thành công!{Colors.RESET}")
    print(f"{Colors.YELLOW}• Số lượng URL: {len(urls)}")
    print(f"• Khoảng thời gian: {interval} giây")
    print(f"• Bắt đầu treo bot...{Colors.RESET}")
    print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")
    
    # Đếm số lần thực hiện
    count = 0
    
    try:
        while True:
            count += 1
            print(f"{Colors.MAGENTA}[Lần {count}] Bắt đầu truy cập...{Colors.RESET}")
            
            success_count = 0
            for i, url in enumerate(urls, 1):
                print(f"\n{Colors.WHITE}[{i}/{len(urls)}] Đang xử lý: {url}{Colors.RESET}")
                if fetch_url(url):
                    success_count += 1
            
            print(f"\n{Colors.BLUE}• Kết quả lần {count}:")
            print(f"  - Thành công: {success_count}/{len(urls)}")
            print(f"  - Chờ {interval} giây trước khi tiếp tục...{Colors.RESET}")
            print(f"{Colors.CYAN}{'-'*60}{Colors.RESET}")
            
            # Đếm ngược thời gian
            for remaining in range(interval, 0, -1):
                print(f"\r{Colors.GRAY}⌛ Tiếp tục sau: {remaining} giây...{Colors.RESET}", end="")
                time.sleep(1)
            print()
            
    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}⚠ Đã dừng chương trình!")
        print(f"✓ Tổng số lần thực hiện: {count}{Colors.RESET}")
        print(f"{Colors.CYAN}Cảm ơn bạn đã sử dụng!{Colors.RESET}")

if __name__ == "__main__":
    # Kiểm tra thư viện cần thiết
    try:
        import requests
    except ImportError:
        print(f"{Colors.RED}Lỗi: Thư viện 'requests' chưa được cài đặt!")
        print("Cài đặt bằng lệnh: pip install requests{Colors.RESET}")
        exit(1)
    
    main()
