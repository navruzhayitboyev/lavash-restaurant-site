# Lavash — taom yetkazib berish tizimi

FastAPI, SQLAlchemy, PostgreSQL, SQLite, Vanilla JavaScript va Aiogram asosida ishlab chiqilgan taom yetkazib berish platformasi.

Loyiha uchta asosiy qismdan iborat:

- **Frontend:** mijozlar uchun taomlarni ko‘rish va buyurtma berish sayti.
- **Backend:** FastAPI asosidagi REST API va ma’lumotlar bazasi.
- **Admin panel:** mahsulotlar, buyurtmalar, kategoriyalar, bannerlar, filiallar va sozlamalarni boshqarish.
- **Telegram bot:** mijozlar orqali buyurtma qabul qilish va administratorga xabar yuborish.

Sayt uchta tilni qo‘llab-quvvatlaydi: o‘zbek, rus va ingliz tillari.

---

## 1. Texnologiyalar

### Backend
- Python 3.10+
- FastAPI
- SQLAlchemy 2
- SQLite — lokal ishlab chiqish uchun
- PostgreSQL — production muhit uchun
- Psycopg 3
- PyJWT
- Uvicorn
- Python Multipart

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- REST API

### Telegram bot
- Aiogram 3
- HTTPX
- Python Dotenv

### Ma’lumotlar bazasi
- Neon PostgreSQL — production server uchun
- SQLite — lokal ishlab chiqish va migratsiya uchun

---

## 2. Loyiha tuzilishi

```text
lavash-app/
│
├── backend/
│   ├── app/
│   │   ├── routers/
│   │   │   ├── admin.py
│   │   │   ├── auth.py
│   │   │   ├── bot.py
│   │   │   ├── menu.py
│   │   │   └── orders.py
│   │   │
│   │   ├── __init__.py
│   │   ├── app_settings.py
│   │   ├── database.py
│   │   ├── i18n.py
│   │   ├── main.py
│   │   ├── models.py
│   │   ├── notify.py
│   │   ├── schemas.py
│   │   └── security.py
│   │
│   ├── uploads/
│   ├── create_admin.py
│   ├── migrate_sqlite_to_postgres.py
│   ├── requirements.txt
│   ├── seed.py
│   └── .env.example
│
├── frontend/
│   ├── img/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── admin.html
│   ├── admin.css
│   └── admin.js
│
├── bot/
│   ├── bot.py
│   ├── requirements.txt
│   └── .env.example
│
├── .gitignore
└── README.md
```

---

## 3. Lokal ishga tushirish

### Talablar

- Python 3.10 yoki undan yuqori versiya
- Git
- PyCharm yoki boshqa Python IDE

### 3.1. Repository'ni yuklab olish

```bash
git clone https://github.com/navruzhayitboyev/lavash-restaurant-site.git
cd lavash-restaurant-site
```

### 3.2. Virtual muhit yaratish

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3.3. Backend kutubxonalarini o‘rnatish

```bash
pip install -r backend/requirements.txt
```

### 3.4. Environment sozlamalari

`backend` papkasidagi `.env.example` faylidan `.env` yarating.

Windows PowerShell:

```powershell
Copy-Item backend/.env.example backend/.env
```

`.env` faylini ochib, kerakli qiymatlarni kiriting.

Maxfiy sozlamalar:
- `SECRET_KEY`
- `DATABASE_URL`
- `BOT_SECRET`

Haqiqiy maxfiy qiymatlarni GitHub'ga yuklamang.

### 3.5. Backend'ni ishga tushirish

Loyiha asosiy papkasida:

```powershell
cd backend
```

Keyin:

```powershell
uvicorn app.main:app --reload --env-file .env
```

Lokal manzillar:

- Sayt: http://127.0.0.1:8000
- Admin panel: http://127.0.0.1:8000/admin
- API hujjatlari: http://127.0.0.1:8000/docs

---

## 4. Ma’lumotlar bazasi

Loyiha SQLAlchemy ORM orqali ma’lumotlar bazasi bilan ishlaydi.

### Lokal muhit

Lokal ishlab chiqishda SQLite ishlatish mumkin:

```env
DATABASE_URL=sqlite:///./lavash.db
```

### Production muhit

Production serverda Neon PostgreSQL ishlatiladi.

```env
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST/DATABASE?sslmode=require
```

Yuqoridagi qiymat faqat namuna. Haqiqiy Neon connection string Render environment variables bo‘limida saqlanadi.

### Ma’lumotlar bazasi jadvallari

Loyihada quyidagi jadvallar mavjud:

| Jadval | Vazifasi |
|---|---|
| users | Foydalanuvchilar va administratorlar |
| categories | Taom kategoriyalari |
| products | Taomlar va mahsulotlar |
| banners | Bosh sahifa bannerlari |
| branches | Restoran filiallari |
| settings | Sayt sozlamalari |
| orders | Buyurtmalar |
| order_items | Buyurtma tarkibidagi mahsulotlar |

### SQLite'dan PostgreSQL'ga migratsiya

Loyihada SQLite ma’lumotlarini PostgreSQL'ga ko‘chirish uchun alohida migratsiya skripti mavjud:

```text
backend/migrate_sqlite_to_postgres.py
```

Migratsiya bajarilishidan oldin maqsadli PostgreSQL bazasi va kerakli jadvallar tayyorlanishi kerak.

---

## 5. Frontend — mijozlar sayti

Frontend mijozlarga taomlarni ko‘rish va buyurtma berish imkoniyatini taqdim etadi.

Asosiy imkoniyatlar:

- Taom kategoriyalarini ko‘rish.
- Mahsulotlar ro‘yxatini ko‘rish.
- Mahsulot rasmlari, nomlari va narxlarini ko‘rish.
- Uchta tilda ishlash: uz / ru / en.
- Savatga mahsulot qo‘shish.
- Buyurtma rasmiylashtirish.
- Telefon raqami va manzil orqali buyurtma berish.
- Filiallar haqida ma’lumot olish.
- Telegram va Instagram havolalari.
- Banner va reklama slayderlari.

Frontend backend API bilan bir xil domen orqali ishlaydi:

```javascript
const API = "/api";
```

---

## 6. Admin panel

Admin panel quyidagi manzilda ishlaydi:

```text
/admin
```

Faqat administrator huquqiga ega foydalanuvchilar kira oladi.

Admin panel imkoniyatlari:

| Bo‘lim | Vazifasi |
|---|---|
| Dashboard | Buyurtmalar va savdo statistikasi |
| Buyurtmalar | Buyurtmalarni ko‘rish va holatini o‘zgartirish |
| Taomlar | Mahsulot qo‘shish, tahrirlash va o‘chirish |
| Kategoriyalar | Kategoriyalarni boshqarish |
| Bannerlar | Bosh sahifa bannerlarini boshqarish |
| Filiallar | Filial manzili, telefoni va ish vaqtini boshqarish |
| Mijozlar | Mijozlar va ularning buyurtmalarini ko‘rish |
| Sozlamalar | Telefon, ish vaqti, yetkazib berish va ijtimoiy tarmoqlar |

### Rasm yuklash

Admin panel orqali mahsulot va banner rasmlarini yuklash mumkin.

Qo‘llab-quvvatlanadigan formatlar:

- JPG / JPEG
- PNG
- WEBP
- GIF

Maksimal fayl hajmi: 5 MB.

Rasmlar backend ichidagi `uploads/` papkasida saqlanadi.

---

## 7. Telegram bot

Telegram bot Aiogram 3 yordamida ishlab chiqilgan.

Bot imkoniyatlari:

- Til tanlash.
- Telefon raqamini yuborish.
- Menyuni ko‘rish.
- Kategoriyalar va mahsulotlarni ko‘rish.
- Savatga mahsulot qo‘shish.
- Buyurtma berish.
- Manzil yoki lokatsiya yuborish.
- Naqd yoki terminal orqali karta to‘lovini tanlash.
- Buyurtmalar tarixini ko‘rish.
- Filiallar haqida ma’lumot olish.
- Yangi buyurtma haqida administratorga xabar yuborish.

### Botni sozlash

`bot/.env.example` faylidan `bot/.env` yarating.

```powershell
Copy-Item bot/.env.example bot/.env
```

Kerakli environment variables:

- `BOT_TOKEN` — Telegram bot tokeni.
- `BOT_SECRET` — backend bilan bot o‘rtasidagi maxfiy kalit.
- `API_URL` — backend serverining asosiy manzili.
- `ADMIN_CHAT_ID` — administrator Telegram ID raqami.

`API_URL` oxiriga `/api` qo‘shilmaydi. Bot API yo‘llarini o‘zi shakllantiradi.

### Botni ishga tushirish

Loyiha asosiy papkasidan:

```powershell
cd bot
```

Kutubxonalarni o‘rnatish:

```powershell
pip install -r requirements.txt
```

Botni ishga tushirish:

```powershell
python bot.py
```

Bot ishlashi uchun backend server ham ishlab turishi kerak.

---

## 8. Rasm fayllari va saqlash

Mahsulot va banner rasmlari quyidagi papkada joylashgan:

```text
backend/uploads/
```

Frontend rasmlarni backend orqali quyidagi yo‘l bilan oladi:

```text
/uploads/filename.webp
```

Production muhitida Render'ning oddiy fayl tizimi doimiy saqlash uchun kafolatlanmagan. Admin panel orqali keyinchalik yuklangan rasmlar yo‘qolmasligi uchun Persistent Disk yoki tashqi fayl saqlash xizmatidan foydalanish kerak.

---

## 9. Render orqali deploy qilish

Loyihaning production muhiti quyidagi xizmatlardan foydalanadi:

- Render — backend va frontend hosting.
- Neon — PostgreSQL ma’lumotlar bazasi.
- Render Background Worker — Telegram bot uchun.

### Backend Web Service

Repository:

```text
lavash-restaurant-site
```

Build Command:

```bash
pip install -r backend/requirements.txt
```

Start Command:

```bash
uvicorn --app-dir backend app.main:app --host 0.0.0.0 --port $PORT
```

Root Directory:

```text
.
```

### Backend environment variables

Render Environment bo‘limida quyidagilar sozlanadi:

```text
DATABASE_URL
SECRET_KEY
BOT_SECRET
```

Qiymatlar maxfiy saqlanishi kerak.

### Telegram bot

Bot backend'dan alohida Background Worker sifatida ishga tushiriladi.

Root Directory:

```text
bot
```

Build Command:

```bash
pip install -r requirements.txt
```

Start Command:

```bash
python bot.py
```

Environment variables:

```text
BOT_TOKEN
BOT_SECRET
API_URL
ADMIN_CHAT_ID
```

`BOT_SECRET` backenddagi qiymat bilan bir xil bo‘lishi kerak.

`API_URL` — Render'dagi backend xizmatining asosiy URL manzili.

---

## 10. Xavfsizlik

Production muhitida quyidagilarga rioya qilish kerak:

- `SECRET_KEY` uchun kuchli va tasodifiy qiymat ishlatish.
- `BOT_SECRET` uchun kuchli maxfiy qiymat ishlatish.
- Administrator parolini standart holatda qoldirmaslik.
- Maxfiy ma’lumotlarni `.env` fayllarida saqlash.
- `.env` fayllarini GitHub'ga yuklamaslik.
- HTTPS orqali ishlash.
- Admin API endpointlarini himoyalash.
- Ma’lumotlar bazasi parolini oshkor qilmaslik.

---

## 11. Muhim eslatmalar

- Lokal muhitda SQLite ishlatilishi mumkin.
- Production muhitda Neon PostgreSQL ishlatiladi.
- Telegram bot backend REST API orqali ishlaydi.
- Botning ayrim vaqtinchalik holatlari xotirada saqlanadi. Bot qayta ishga tushganda savat va til holati tiklanmasligi mumkin.
- Karta orqali to‘lov tanlovi kuryerdagi terminal orqali amalga oshiriladi. Click va Payme integratsiyasi mavjud deb hisoblanmaydi.
- Yuklangan rasmlarning doimiy saqlanishi uchun production muhitida persistent storage kerak.

---

## 12. Mualliflik va loyiha

**Repository:**  
https://github.com/navruzhayitboyev/lavash-restaurant-site

Loyiha FastAPI, SQLAlchemy, PostgreSQL, JavaScript va Aiogram texnologiyalari yordamida ishlab chiqilgan.