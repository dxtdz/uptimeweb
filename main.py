import requests
import time
import os
import random
from datetime import datetime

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
{Colors.RED} ██╗  ██╗██╗   ██╗███████╗███╗   ██╗████████╗██╗  ██╗ █████╗ ███╗   ██╗ ██████╗ 
{Colors.RED} ╚██╗██╔╝██║   ██║██╔════╝████╗  ██║╚══██╔══╝██║  ██║██╔══██╗████╗  ██║██╔════╝ 
{Colors.RED}  ╚███╔╝ ██║   ██║█████╗  ██╔██╗ ██║   ██║   ███████║███████║██╔██╗ ██║██║  ███╗
{Colors.RED}  ██╔██╗ ██║   ██║██╔══╝  ██║╚██╗██║   ██║   ██╔══██║██╔══██║██║╚██╗██║██║   ██║
{Colors.RED} ██╔╝ ██╗╚██████╔╝███████╗██║ ╚████║   ██║   ██║  ██║██║  ██║██║ ╚████║╚██████╔╝
{Colors.RED} ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ 
{Colors.WHITE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
{Colors.CYAN}            🤖 BOT TREO LINK AUTO - XUANTHANG CODE 🤖
{Colors.YELLOW}            
{Colors.WHITE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{Colors.RESET}
    """
    print(logo)

def check_internet():
    """Kiểm tra kết nối internet"""
    try:
        requests.get("https://www.google.com", timeout=5)
        return True
    except:
        return False

def log_success(url):
    """Ghi log thành công"""
    with open('success_log.txt', 'a', encoding='utf-8') as f:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"[{timestamp}] ✓ {url}\n")

def log_error(url, error):
    """Ghi log lỗi"""
    with open('error_log.txt', 'a', encoding='utf-8') as f:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        f.write(f"[{timestamp}] ✗ {url} - {error}\n")

def fetch_url(url, timeout=15):
    """
    Truy cập URL và xử lý kết quả
    
    Args:
        url (str): URL cần truy cập
        timeout (int): Thời gian timeout
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Cache-Control': 'max-age=0'
    }
    
    try:
        # Thử với HTTPS trước, nếu fail thì thử HTTP
        if url.startswith('http://'):
            urls_to_try = [url, url.replace('http://', 'https://')]
        elif url.startswith('https://'):
            urls_to_try = [url, url.replace('https://', 'http://')]
        else:
            urls_to_try = ['https://' + url, 'http://' + url]
        
        for try_url in urls_to_try:
            try:
                response = requests.get(try_url, headers=headers, timeout=timeout, allow_redirects=True)
                response.raise_for_status()
                
                # Phân tích kết quả
                content_length = len(response.content)
                status_code = response.status_code
                
                # Kiểm tra nội dung
                if content_length < 500:
                    print(f"{Colors.YELLOW}⚠ Cảnh báo: Nội dung trả về rất nhỏ ({content_length} bytes){Colors.RESET}")
                
                # Hiển thị kết quả
                print(f"{Colors.GREEN}✓ Thành công: {try_url}")
                print(f"  ├─ Status: {status_code}")
                print(f"  ├─ Size: {content_length:,} bytes")
                print(f"  └─ Time: {response.elapsed.total_seconds():.2f}s{Colors.RESET}")
                
                # Ghi log
                log_success(try_url)
                return True
                
            except requests.RequestException:
                continue  # Thử URL tiếp theo
        
        # Nếu tất cả đều fail
        raise requests.RequestException("Không thể kết nối với cả HTTP và HTTPS")
        
    except requests.HTTPError as http_err:
        error_msg = f"HTTP {response.status_code}: {http_err}"
        print(f"{Colors.RED}✗ Lỗi HTTP: {error_msg}{Colors.RESET}")
        log_error(url, error_msg)
        return False
    except requests.Timeout:
        print(f"{Colors.YELLOW}⚠ Timeout sau {timeout} giây{Colors.RESET}")
        log_error(url, "Timeout")
        return False
    except requests.ConnectionError:
        print(f"{Colors.RED}✗ Lỗi kết nối: Không thể kết nối đến server{Colors.RESET}")
        log_error(url, "Connection Error")
        return False
    except requests.RequestException as err:
        print(f"{Colors.RED}✗ Lỗi: {err}{Colors.RESET}")
        log_error(url, str(err))
        return False

def get_user_input():
    """Lấy thông tin đầu vào từ người dùng"""
    print(f"{Colors.CYAN}{'='*60}{Colors.RESET}")
    
    # Nhập số lượng URL
    while True:
        try:
            n = int(input(f"{Colors.CYAN}📝 Nhập số lượng link cần treo: {Colors.RESET}"))
            if n > 0:
                break
            else:
                print(f"{Colors.RED}❌ Số lượng phải lớn hơn 0!{Colors.RESET}")
        except ValueError:
            print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!{Colors.RESET}")
    
    # Nhập các URL
    urls = []
    print(f"{Colors.YELLOW}📌 Nhập links (không cần http://):{Colors.RESET}")
    for i in range(n):
        while True:
            url = input(f"{Colors.CYAN}  Link {i + 1}: {Colors.RESET}").strip()
            if url:
                # Xóa http:// hoặc https:// nếu có để xử lý sau
                url = url.replace('http://', '').replace('https://', '').split('/')[0]
                urls.append(url)
                break
            else:
                print(f"{Colors.RED}❌ URL không được để trống!{Colors.RESET}")
    
    # Nhập khoảng thời gian
    while True:
        try:
            interval = int(input(f"{Colors.CYAN}⏱️  Khoảng thời gian (giây): {Colors.RESET}"))
            if interval >= 10:
                break
            else:
                print(f"{Colors.YELLOW}⚠ Nên để > 10 giây để tránh spam{Colors.RESET}")
                confirm = input(f"{Colors.CYAN}  Vẫn tiếp tục? (y/n): {Colors.RESET}").lower()
                if confirm == 'y':
                    break
        except ValueError:
            print(f"{Colors.RED}❌ Vui lòng nhập số hợp lệ!{Colors.RESET}")
    
    return urls, interval

def display_stats(success_count, total, start_time):
    """Hiển thị thống kê"""
    elapsed = time.time() - start_time
    success_rate = (success_count / total) * 100 if total > 0 else 0
    
    stats = f"""
{Colors.BLUE}📊 THỐNG KÊ:
├─ Thành công: {Colors.GREEN}{success_count}/{total}
├─ Tỷ lệ: {Colors.YELLOW}{success_rate:.1f}%
└─ Thời gian: {Colors.MAGENTA}{elapsed:.0f} giây{Colors.RESET}
    """
    print(stats)

def main():
    """Hàm chính của chương trình"""
    try:
        clear_screen()
        display_logo()
        
        # Kiểm tra thư viện requests
        try:
            import requests
        except ImportError:
            print(f"{Colors.RED}❌ Lỗi: Thư viện 'requests' chưa được cài đặt!")
            print(f"{Colors.YELLOW}💡 Cài đặt bằng lệnh: pip install requests{Colors.RESET}")
            input("\nNhấn Enter để thoát...")
            return
        
        # Kiểm tra internet
        print(f"{Colors.YELLOW}🔄 Đang kiểm tra kết nối internet...{Colors.RESET}")
        if not check_internet():
            print(f"{Colors.RED}❌ Không có kết nối internet! Vui lòng kiểm tra lại.{Colors.RESET}")
            input("Nhấn Enter để thoát...")
            return
        print(f"{Colors.GREEN}✅ Kết nối internet OK{Colors.RESET}\n")
        
        # Lấy thông tin từ người dùng
        urls, interval = get_user_input()
        
        # Xác nhận
        print(f"\n{Colors.GREEN}✅ Đã cài đặt thành công!{Colors.RESET}")
        print(f"{Colors.CYAN}📋 THÔNG TIN CẤU HÌNH:")
        print(f"  ├─ Số lượng URL: {len(urls)}")
        print(f"  ├─ Danh sách links:")
        for i, url in enumerate(urls, 1):
            print(f"  │  {i}. {url}")
        print(f"  └─ Thời gian: {interval} giây{Colors.RESET}")
        
        confirm = input(f"\n{Colors.YELLOW}🚀 Bắt đầu treo bot? (y/n): {Colors.RESET}").lower()
        if confirm != 'y':
            print(f"{Colors.YELLOW}👋 Tạm biệt!{Colors.RESET}")
            return
        
        print(f"\n{Colors.GREEN}🎯 BẮT ĐẦU TREO BOT...{Colors.RESET}")
        print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")
        
        # Khởi tạo biến
        count = 0
        total_success = 0
        total_requests = 0
        start_program = time.time()
        
        try:
            while True:
                count += 1
                loop_start = time.time()
                
                print(f"{Colors.MAGENTA}🔷 LẦN CHẠY #{count}{Colors.RESET}")
                print(f"{Colors.GRAY}{'─'*50}{Colors.RESET}")
                
                success_count = 0
                for i, url in enumerate(urls, 1):
                    print(f"\n{Colors.WHITE}📍 [{i}/{len(urls)}] Đang xử lý: {url}{Colors.RESET}")
                    
                    if fetch_url(url):
                        success_count += 1
                        total_success += 1
                    total_requests += 1
                    
                    # Random delay giữa các request
                    if i < len(urls):
                        delay = random.uniform(1, 3)
                        print(f"{Colors.GRAY}⏳ Chờ {delay:.1f}s trước link tiếp theo...{Colors.RESET}")
                        time.sleep(delay)
                
                # Hiển thị thống kê
                loop_time = time.time() - loop_start
                print(f"\n{Colors.CYAN}📈 KẾT QUẢ LẦN {count}:")
                print(f"  ├─ Thành công: {Colors.GREEN}{success_count}/{len(urls)}")
                print(f"  ├─ Thời gian xử lý: {loop_time:.1f}s")
                print(f"  └─ Tổng thành công: {total_success}/{total_requests}{Colors.RESET}")
                
                # Hiển thị thống kê tổng
                display_stats(total_success, total_requests, start_program)
                
                # Đếm ngược
                print(f"{Colors.YELLOW}⏰ Chờ {interval} giây...{Colors.RESET}")
                for remaining in range(interval, 0, -1):
                    if remaining % 10 == 0 or remaining <= 5:
                        print(f"\r{Colors.GRAY}⌛ Tiếp tục sau: {remaining:3d} giây{Colors.RESET}", end="")
                    time.sleep(1)
                print(f"\r{Colors.GREEN}✅ Tiếp tục!{' ' * 30}{Colors.RESET}")
                print(f"{Colors.CYAN}{'='*60}{Colors.RESET}\n")
                
        except KeyboardInterrupt:
            print(f"\n\n{Colors.YELLOW}⚠ ĐÃ DỪNG CHƯƠNG TRÌNH{Colors.RESET}")
            
            # Thống kê cuối cùng
            total_time = time.time() - start_program
            hours = int(total_time // 3600)
            minutes = int((total_time % 3600) // 60)
            seconds = int(total_time % 60)
            
            print(f"\n{Colors.CYAN}📊 THỐNG KÊ TỔNG KẾT:")
            print(f"  ├─ Số lần chạy: {count}")
            print(f"  ├─ Tổng requests: {total_requests}")
            print(f"  ├─ Thành công: {Colors.GREEN}{total_success}{Colors.CYAN}")
            print(f"  ├─ Thất bại: {Colors.RED}{total_requests - total_success}{Colors.CYAN}")
            print(f"  ├─ Tỷ lệ thành công: {Colors.YELLOW}{(total_success/total_requests*100):.1f}%{Colors.CYAN}")
            print(f"  └─ Thời gian chạy: {Colors.MAGENTA}{hours}h {minutes}m {seconds}s{Colors.RESET}")
            
            print(f"\n{Colors.GREEN}📁 Log được lưu tại:")
            print(f"  ├─ success_log.txt")
            print(f"  └─ error_log.txt{Colors.RESET}")
            
            print(f"\n{Colors.YELLOW}🙏 Cảm ơn bạn đã sử dụng bot của Xuân Thắng!{Colors.RESET}")
            print(f"{Colors.CYAN}💝 Ủng hộ tác giả tại: Cardgiare.com{Colors.RESET}")
            
    except Exception as e:
        print(f"{Colors.RED}❌ Lỗi không mong đợi: {e}{Colors.RESET}")
        import traceback
        traceback.print_exc()
        input("\nNhấn Enter để thoát...")

if __name__ == "__main__":
    main()
