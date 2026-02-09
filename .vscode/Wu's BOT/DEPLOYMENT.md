# Deployment Guide: Bot Telegram 24/7

Panduan lengkap deploy bot Anda agar berjalan non-stop di cloud atau VPS.

---

## OPSI 1: Railway (Paling Mudah, Gratis Trial)

Railway adalah PaaS yang support Python. Gratis domain, environment variables terkelola otomatis.

### Setup Railway:

1. **Daftar** di [railway.app](https://railway.app) (login pakai GitHub)

2. **Siapkan repo di GitHub**:
   ```bash
   git add .
   git commit -m "Add deployment config"
   git push origin main
   ```

3. **Buat project baru di Railway**:
   - Klik "Create New Project"
   - Pilih "Deploy from GitHub"
   - Hubungkan repo Anda
   - Pilih branch (main/master)

4. **Set environment variable**:
   - Di Railway dashboard, buka project Anda
   - Klik "Variables" 
   - Tambah:
     ```
     TELEGRAM_TOKEN = your_bot_token_here
     ```

5. **Deploy**:
   - Railway otomatis deploy saat push ke GitHub
   - Monitor di "Deployments" tab
   - Bot akan start running langsung

### Cost:
- **Gratis** 5$ per bulan (free tier)
- Cukup untuk bot polling sederhana
- Upgrade jika kehabisan: $5-20/bulan

---

## OPSI 2: VPS + Systemd (Kontrol Penuh)

Untuk full control, gunakan VPS (DigitalOcean, Vultr, Hetzner, etc).

### Prerequisites:
- VPS dengan **Ubuntu 20.04+** (~$3-5/bulan)
- SSH access ke VPS
- Domain atau IP VPS

### Setup Step-by-step:

#### 1. SSH ke VPS:
```bash
ssh root@your_vps_ip
```

#### 2. Update sistem & install Python:
```bash
apt update
apt upgrade -y
apt install -y python3 python3-pip python3-venv git
```

#### 3. Create bot user (best practice):
```bash
useradd -m botuser
su - botuser
```

#### 4. Clone repo:
```bash
cd /home/botuser
git clone https://github.com/your-username/your-repo wu-bot
cd wu-bot
```

#### 5. Setup Python virtualenv:
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 6. Create `.env` file:
```bash
cp .env.example .env
nano .env
```
Isi:
```
TELEGRAM_TOKEN=your_bot_token_here
```
Simpan: `Ctrl+X` → `Y` → Enter

#### 7. Test bot (optional):
```bash
python bot_telegram.py
```
Jika jalan tanpa error, tekan `Ctrl+C` untuk stop.

#### 8. Setup systemd service:
Kembali ke root:
```bash
exit
sudo cp /home/botuser/wu-bot/telegram-bot.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot.service
sudo systemctl start telegram-bot.service
```

#### 9. Verifikasi status:
```bash
sudo systemctl status telegram-bot.service
```
Output harusnya `active (running)`.

#### 10. View logs (debugging):
```bash
sudo journalctl -u telegram-bot.service -f
```

### Troubleshooting:

**Bot tidak jalan?**
```bash
sudo systemctl restart telegram-bot.service
sudo journalctl -u telegram-bot.service -n 50  # lihat 50 baris terakhir log
```

**Mau update bot?**
```bash
cd /home/botuser/wu-bot
git pull
sudo systemctl restart telegram-bot.service
```

**Mau check VPS resources**:
```bash
top  # atau 'htop' jika installed
df -h  # disk usage
```

---

## Perbandingan:

| Fitur | Railway | VPS + Systemd |
|-------|---------|---------------|
| Setup waktu | 5 menit | 20 menit |
| Cost | $0-5/bulan | $3-5/bulan |
| Kontrol | Terbatas | Penuh |
| Monitoring | Built-in dashboard | Manual / tools |
| Scaling | Otomatis | Manual |
| Cocok untuk | Beginner / prototype | Production / custom |

---

## Rekomendasi:

- **Baru & ingin cepat?** → Gunakan **Railway** (cukup push ke GitHub).
- **Sudah production ready?** → Gunakan **VPS + Systemd** (lebih stabil, kontrol).

---

Need help? DM atau buat issue di repo.
