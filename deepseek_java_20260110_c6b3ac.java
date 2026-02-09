import java.util.Scanner;

public class CmdGUI {
    // Warna untuk Windows CMD
    public static final String RESET = "\u001B[0m";
    public static final String RED = "\u001B[31m";
    public static final String GREEN = "\u001B[32m";
    public static final String YELLOW = "\u001B[33m";
    public static final String BLUE = "\u001B[34m";
    public static final String PURPLE = "\u001B[35m";
    public static final String CYAN = "\u001B[36m";
    public static final String WHITE = "\u001B[37m";
    
    // Background colors
    public static final String BG_BLACK = "\u001B[40m";
    public static final String BG_RED = "\u001B[41m";
    public static final String BG_GREEN = "\u001B[42m";
    public static final String BG_YELLOW = "\u001B[43m";
    
    // Formatting
    public static final String BOLD = "\u001B[1m";
    
    private static Scanner scanner = new Scanner(System.in);
    
    public static void clearScreen() {
        try {
            if (System.getProperty("os.name").contains("Windows")) {
                new ProcessBuilder("cmd", "/c", "cls").inheritIO().start().waitFor();
            } else {
                System.out.print("\033[H\033[2J");
                System.out.flush();
            }
        } catch (Exception e) {
            System.out.println("\n".repeat(50)); // Fallback
        }
    }
    
    public static void printHeader() {
        System.out.println(BLUE + "╔══════════════════════════════════════════════════════════════╗" + RESET);
        System.out.println(BLUE + "║" + CYAN + BOLD + "                 APLIKASI MANAJEMEN DATA                    " + BLUE + "║" + RESET);
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
    }
    
    public static void printFooter() {
        System.out.println(BLUE + "╚══════════════════════════════════════════════════════════════╝" + RESET);
    }
    
    public static void printMenu() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + WHITE + "  Pilih Menu:" + " ".repeat(46) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [1] " + WHITE + "📁 Lihat Data Mahasiswa" + " ".repeat(30) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [2] " + WHITE + "📝 Tambah Data Mahasiswa" + " ".repeat(29) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [3] " + WHITE + "✏️  Edit Data Mahasiswa" + " ".repeat(30) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [4] " + WHITE + "🗑️  Hapus Data Mahasiswa" + " ".repeat(29) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [5] " + WHITE + "📊 Tampilkan Statistik" + " ".repeat(30) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [6] " + WHITE + "⚙️  Pengaturan" + " ".repeat(41) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  [7] " + WHITE + "❌ Keluar" + " ".repeat(45) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        printFooter();
        System.out.print(YELLOW + "\n  ➤ Pilihan Anda: " + RESET);
    }
    
    public static void viewData() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + CYAN + BOLD + "                    DATA MAHASISWA                      " + BLUE + "║" + RESET);
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  No.  NIM         Nama                 Jurusan           IPK  " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + "─".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  1.  20230001     Andi Wijaya          Teknik Informatika  3.75 " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  2.  20230002     Budi Santoso         Sistem Informasi    3.50 " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  3.  20230003     Citra Lestari        Teknik Komputer     3.80 " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  4.  20230004     Dedi Kurniawan       Manajemen Informatika3.65" + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  Total data: 4 mahasiswa" + " ".repeat(35) + BLUE + "║" + RESET);
        printFooter();
        System.out.print(YELLOW + "\n  Tekan ENTER untuk kembali..." + RESET);
        scanner.nextLine();
    }
    
    public static void addData() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + CYAN + BOLD + "                TAMBAH DATA MAHASISWA                   " + BLUE + "║" + RESET);
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
        
        System.out.print(BLUE + "║" + WHITE + "  NIM     : " + RESET);
        String nim = scanner.nextLine();
        
        System.out.print(BLUE + "║" + WHITE + "  Nama    : " + RESET);
        String nama = scanner.nextLine();
        
        System.out.print(BLUE + "║" + WHITE + "  Jurusan : " + RESET);
        String jurusan = scanner.nextLine();
        
        System.out.print(BLUE + "║" + WHITE + "  IPK     : " + RESET);
        String ipk = scanner.nextLine();
        
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
        System.out.println(BLUE + "║" + GREEN + "  ✓ Data berhasil ditambahkan!" + " ".repeat(30) + BLUE + "║" + RESET);
        printFooter();
        System.out.print(YELLOW + "\n  Tekan ENTER untuk kembali..." + RESET);
        scanner.nextLine();
    }
    
    public static void showStatistics() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + CYAN + BOLD + "                     STATISTIK                        " + BLUE + "║" + RESET);
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  📊 Statistik Data Mahasiswa:" + " ".repeat(30) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Total Mahasiswa     : " + GREEN + "4" + " ".repeat(33) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • IPK Tertinggi       : " + GREEN + "3.80" + " ".repeat(31) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • IPK Terendah        : " + GREEN + "3.50" + " ".repeat(31) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Rata-rata IPK       : " + GREEN + "3.68" + " ".repeat(31) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  📈 Distribusi Jurusan:" + " ".repeat(34) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Teknik Informatika  : " + GREEN + "1" + " mahasiswa" + " ".repeat(23) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Sistem Informasi    : " + GREEN + "1" + " mahasiswa" + " ".repeat(23) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Teknik Komputer     : " + GREEN + "1" + " mahasiswa" + " ".repeat(23) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  • Manajemen Informatika:" + GREEN + "1" + " mahasiswa" + " ".repeat(22) + BLUE + "║" + RESET);
        printFooter();
        System.out.print(YELLOW + "\n  Tekan ENTER untuk kembali..." + RESET);
        scanner.nextLine();
    }
    
    public static void settings() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + CYAN + BOLD + "                     PENGATURAN                        " + BLUE + "║" + RESET);
        System.out.println(BLUE + "╠══════════════════════════════════════════════════════════════╣" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  [1] " + "Ganti Tema Warna" + " ".repeat(39) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  [2] " + "Ubah Ukuran Font" + " ".repeat(39) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  [3] " + "Reset Pengaturan" + " ".repeat(39) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + WHITE + "  [4] " + "Kembali ke Menu Utama" + " ".repeat(34) + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + YELLOW + "  ⚠  Pengaturan hanya tersedia di versi GUI lengkap" + " ".repeat(8) + BLUE + "║" + RESET);
        printFooter();
        System.out.print(YELLOW + "\n  Pilihan: " + RESET);
        scanner.nextLine();
    }
    
    public static void exitApp() {
        clearScreen();
        printHeader();
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + CYAN + BOLD + "              TERIMA KASIH TELAH MENGGUNAKAN            " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + GREEN + "                 APLIKASI MANAJEMEN DATA                 " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        System.out.println(BLUE + "║" + YELLOW + "                    Sampai Jumpa Kembali!                   " + BLUE + "║" + RESET);
        System.out.println(BLUE + "║" + " ".repeat(58) + "║" + RESET);
        printFooter();
        System.out.println();
    }
    
    public static void main(String[] args) {
        boolean running = true;
        
        while (running) {
            printMenu();
            String choice = scanner.nextLine();
            
            switch (choice) {
                case "1":
                    viewData();
                    break;
                case "2":
                    addData();
                    break;
                case "3":
                    clearScreen();
                    System.out.println(RED + "\n  ⚠  Fitur edit data dalam pengembangan!\n" + RESET);
                    System.out.print(YELLOW + "  Tekan ENTER untuk kembali..." + RESET);
                    scanner.nextLine();
                    break;
                case "4":
                    clearScreen();
                    System.out.println(RED + "\n  ⚠  Fitur hapus data dalam pengembangan!\n" + RESET);
                    System.out.print(YELLOW + "  Tekan ENTER untuk kembali..." + RESET);
                    scanner.nextLine();
                    break;
                case "5":
                    showStatistics();
                    break;
                case "6":
                    settings();
                    break;
                case "7":
                    exitApp();
                    running = false;
                    break;
                default:
                    System.out.println(RED + "\n  ❌ Pilihan tidak valid! Silakan pilih 1-7." + RESET);
                    System.out.print(YELLOW + "  Tekan ENTER untuk melanjutkan..." + RESET);
                    scanner.nextLine();
                    break;
            }
        }
        
        scanner.close();
    }
}