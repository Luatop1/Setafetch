import platform
import distro
import sys
import subprocess
import os
import re
import psutil
import socket
import locale
from colorama import Fore, Style
import distro

arch_ascii = r"""
.
.          ./\.
.         ./jo\.
.        ./jojj\.
.       ./oojooj\.
.      ./ssooojjj\.
.     ./ooj_.-__oj\.
.    ./joj%    7jjj\.
.   ./oooo@    @oojj\.
.  ./#%&}$]    [${&%#\.
. ./#/              \#\.
"""

mint_ascii = """
   jj
   jj       jjjjjj  jjjjjj
   jj      j     j j      j
   jj     jj     jj       jj
   jj     jj     jj       jj
   jj     jj     jj       jj
   jj     jj     jj       jj
    jj                    jj
     jjjjjjjjjjjjjjjjjjjjjj
"""

debian_ascii = r"""
    ._,met$$$$$$$$$gg.
   ,g00000000000000000P.
  ,pS                 $$$
  f0        #gg.       ££b
  $$       $$         %b$
   00.     $%        ###
    00\      $$$b&&3._
      .00.
        .bb
          ..b
            .--@.__
"""

kali_ascii = """
  ----------
         ----ccc0xc,.
         ..""...""'lx0c.
  _____------------"":ld;
            c";;;:::;,,..x,
        .."'''.           0Xx0c;,..   ...
    ----               ,O0NKc;lx00ccd;;.;.,,
                     Omo                  :dd0.
                    d,MC                     :00;
                    0M.;                      .:0c.
                     ;Wd
                      ;Xc0
                       ,cd000d::,.
                            ..,':;xd00dl::.,
                                      .::d0c..,,.
                                           .:d   .::.
                                            'd,    .;;,
                                              ;l      .,
                                               c        .
"""

fedora_ascii = """
                 .dll.
              kOWM00KCMMk
             MK.       .MM;
             MK
             MK
      .xcccc MKccc
    0XMCCGJ: MKmmc
   MK.       MK
  MK        .MK
  MK       .MK
    GHdNKGGJ
      .dl.
"""

windows_ascii = r"""
&*~##`+=()s   &*~##`+=()s
%$*Q~D({$¬*   %$*Q~D({$¬*
E($@~E:+-&7   E($@~E:+-&7
£*'$&(<*#¬(   £*'$&(<*#¬(

&*~##`+=()s   &*~##`+=()s
%$*Q~D({$¬*   %$*Q~D({$¬*
E($@~E:+-&7   E($@~E:+-&7
£*'$&(<*#¬(   £*'$&(<*#¬(
"""

other_ascii = r"""
     NOT
  SUPPORTING
     YOUR
      OS
"""

def get_os_name():
    if sys.platform.startswith("win"):
        return "windows"
    elif sys.platform.startswith("darwin"):
        return "macos"
    elif sys.platform.startswith("linux"):
        return "linux"
    else:
        return "unknown"



class Neofetch:
    os_name = None
    kernel = None
    host = None
    gpu = None
    cpu = None
    local_ip = None
    localization = None
    setafetch_version = "BETA Version (1.0)"
    credits = "Open source on github Luatop1, Tiktok @setapis"

    def get_os_name(self):
        architecture = platform.machine()

        if platform.system() == "Linux":
            name = distro.name(pretty=True)
            return f"{name} {architecture}"
        elif platform.system() == "Windows":
            version = platform.release()
            return f"Windows {version} {architecture}"

    def get_kernel(self):
        system = platform.system()
        release = platform.release()
        return f"{system} {release}"

    def get_host_model(self):
        if platform.system() == "Windows":
            try:
                return subprocess.check_output(
                    ["wmic", "csproduct", "get", "name"], text=True
                ).splitlines()[1].strip()
            except Exception:
                return platform.node()
        elif platform.system() == "Linux":
            path = "/sys/devices/virtual/dmi/id/product_name"
            if os.path.exists(path):
                return open(path).read().strip()
            return platform.node()
        else:
            return platform.node()

    def get_gpu(self):
        system = platform.system()
        try:
            if system == "Linux":
                out = subprocess.check_output(["lspci"], text=True)
                for line in out.splitlines():
                    if re.search("VGA|3D", line, re.I):
                        return line.split(":")[-1].strip()
            elif system == "Windows":
                out = subprocess.check_output(
                    ["wmic", "path", "win32_VideoController", "get", "name"], text=True
                ).splitlines()
                gpus = [l.strip() for l in out if l.strip() and "Name" not in l]
                if gpus:
                    return gpus[0]
        except Exception:
            return "Unknown GPU"
        return "Unknown GPU"

    def get_cpu(self):
        system = platform.system()
        name = "Unknown CPU"
        cores = psutil.cpu_count(logical=True)

        try:
            if system == "Windows":
                out = subprocess.check_output(
                    ["wmic", "cpu", "get", "Name"], text=True
                ).splitlines()
                name = [l.strip() for l in out if l.strip() and "Name" not in l][0]
            elif system == "Linux":
                with open("/proc/cpuinfo") as f:
                    for line in f:
                        if "model name" in line:
                            name = line.split(":", 1)[1].strip()
                            break
        except Exception as error:
            name = platform.processor()

        freq = psutil.cpu_freq()
        ghz = f"{freq.max / 1000:.2f} GHz" if freq and freq.max else ""

        name = re.sub(r"@\s*\d+\.\d+\s*GHz", "", name).strip()

        return f"CPU: {name} ({cores}) @ {ghz}"

    def get_local_ip(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
        except Exception:
            ip = "127.0.0.1"
        finally:
            s.close()
        return ip

    def get_localization(self):
        loc = locale.getlocale()
        encoding = locale.getencoding()


        return f"{loc[0]}.{encoding}"

    def get_ram(self):
        mem = psutil.virtual_memory()
        used_gib = mem.used / (1024 ** 3)
        total_gib = mem.total / (1024 ** 3)

        return f"Memory: {used_gib:.2f} GiB / {total_gib:.2f} GiB"

a = Neofetch()
a.os_name = a.get_os_name()
a.kernel = a.get_kernel()
a.host = a.get_host_model()
a.gpu = a.get_gpu()
a.cpu = a.get_cpu()
a.local_ip = a.get_local_ip()
a.localization = a.get_localization()
#print(f"OS: {a.os_name}\nKernel: {a.kernel}\nHost: {a.host}\nCPU: {a.cpu}\nGPU: {a.gpu}\nRAM: {a.get_ram()}\nLocal IP (wlan0): {a.local_ip}/24\nLocalization: {a.localization}")

info_text = [f"OS: {a.os_name}", f"Kernel: {a.kernel}", f"Host: {a.host}", f"CPU: {a.cpu}", f"GPU: {a.gpu}", f"RAM: {a.get_ram()}", f"Local IP (wlan0): {a.local_ip}/24", f"Localization: {a.localization}", f"Setafetch version: {a.setafetch_version}", f"Credits: {a.credits}"]



if get_os_name() == "windows":
    art_lines = windows_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.BLUE
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##")

elif get_os_name() == "linux" and distro.id() == "arch":
    art_lines = arch_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.CYAN
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##", Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##", Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)

elif get_os_name() == "linux" and distro.id() == "mint":
    art_lines = mint_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.LIGHTGREEN_EX
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##", Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##", Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)

elif get_os_name() == "linux" and distro.id() == "kali":
    art_lines = kali_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.MAGENTA
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##", Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##", Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)

elif get_os_name() == "linux" and distro.id() == "debian":
    art_lines = debian_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.RED
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##", Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##", Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)

elif get_os_name() == "linux" and distro.id() == "fedora":
    art_lines = debian_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.MAGENTA
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##", Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##", Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)

else:
    art_lines = other_ascii.strip().splitlines()
    max_width = max(len(line) for line in art_lines)

    ART_COLOR = Fore.LIGHTGREEN_EX
    LABEL_COLOR = Fore.CYAN
    RESET = Style.RESET_ALL

    for i in range(max(len(art_lines), len(info_text))):
        art_line = art_lines[i] if i < len(art_lines) else " " * max_width
        info_line = info_text[i] if i < len(info_text) else ""

        if ":" in info_line:
            key, value = info_line.split(":", 1)
            info_colored = f"{LABEL_COLOR}{key}:{RESET}{value}"
        else:
            info_colored = info_line

        print(f"{ART_COLOR}{art_line:<{max_width}}{RESET}   {info_colored}")

    print("\n                          ", Fore.RED + "##", Fore.YELLOW + "##", Fore.GREEN + "##", Fore.CYAN + "##",
          Fore.LIGHTBLACK_EX + "##")
    print("                          ", Fore.LIGHTWHITE_EX + "##", Fore.LIGHTGREEN_EX + "##", Fore.LIGHTRED_EX + "##",
          Fore.MAGENTA + "##", Fore.BLUE + "##")
    print(Fore.RESET)