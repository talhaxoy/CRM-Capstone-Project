# Nexus CRM

A modern CRM desktop application developed using Python and PyQt6.

Python ve PyQt6 kullanılarak geliştirilen modern bir CRM masaüstü uygulaması.

[English](#english) | [Türkçe](#türkçe)

---

# English

## 1. Project Overview

Nexus CRM is a desktop application designed to manage applications, mentor meetings, interviews and administrative operations.

Week 5 focuses exclusively on frontend development, user interface design and page navigation. Database integration, external APIs and real authentication are outside the current scope.

## 2. Technologies

- Python
- PyQt6
- Object-Oriented Programming (OOP)
- Qt Style Sheets (QSS)
- Git & GitHub

## 3. Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

For Windows users:

```bash
py -m pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

Alternatively:

```bash
py main.py
```

## 4. Project Structure

```text
Nexus_CRM/
├── main.py
├── styles.py
├── README.md
├── requirements.txt
├── .gitignore
├── components/
│   ├── __init__.py
│   ├── sidebar.py
│   └── header.py
├── pages/
│   ├── __init__.py
│   ├── login.py
│   ├── preferences.py
│   ├── preferences_admin.py
│   ├── applications.py
│   ├── mentor_interview.py
│   ├── interviews.py
│   └── admin.py
├── assets/
│   └── icons/
└── tests/
```

## 5. Task Distribution

| Task | Responsibility | Branch |
|---|---|---|
| 1 | Login & Navigation | task1-login-navigation |
| 2 | Design System & Preferences | task2-design-preferences |
| 3 | Applications | task3-applications |
| 4 | Mentor Interview & Interviews | task4-interviews |
| 5 | Admin Menu & UI Testing | task5-admin-testing |

## 6. Design System

**Theme:** Modern SaaS CRM — Dark Sidebar & Light Content

| Element | Color |
|---|---|
| Sidebar | `#111827` |
| Sidebar Hover | `#1E293B` |
| Primary | `#4F46E5` |
| Accent | `#818CF8` |
| Background | `#F8FAFC` |
| Card | `#FFFFFF` |
| Border | `#E2E8F0` |
| Text | `#0F172A` |
| Secondary Text | `#64748B` |

### Design Standards

- Font: Segoe UI
- Initial window size: 1200 × 750 px
- Minimum window size: 900 × 600 px
- Sidebar width: 220 px
- Button height: 42 px
- Button border radius: 8 px
- Card border radius: 12 px
- Consistent spacing and typography
- Responsive layouts
- Hover and pressed effects
- English user interface

## 7. Navigation System

The application uses `QStackedWidget` to manage multiple pages within a single window.

Each page inherits from `QWidget` and receives the main window as its controller.

To navigate to another page:

```python
self.controller.show_page("applications")
```

To return to the appropriate Preferences page according to the user role:

```python
self.controller.show_preferences()
```

Available page names:

- `login`
- `preferences`
- `preferences_admin`
- `applications`
- `mentor_interview`
- `interviews`
- `admin`

## 8. Development Rules

- Work on your assigned branch.
- Do not push directly to the main branch.
- Follow the shared design system.
- Use layouts instead of absolute positioning.
- Keep page classes independent.
- Do not modify another team member's files without coordination.
- Use meaningful commit messages.
- Test your changes before submitting a pull request.

## 9. Current Project Status

- [x] Project skeleton
- [x] Shared color palette
- [x] Main window
- [x] Basic sidebar
- [x] Basic header
- [x] Seven page classes
- [x] Basic page navigation
- [x] Basic UI role control
- [ ] Login interface
- [ ] Detailed page designs
- [ ] Tables and input fields
- [ ] Final styling
- [ ] Integration and final testing

The current role control is intended for UI demonstration only and does not provide real authentication or security.

---

# Türkçe

## 1. Proje Hakkında

Nexus CRM; başvuruları, mentor görüşmelerini, mülakatları ve yönetici işlemlerini yönetmek amacıyla geliştirilen bir masaüstü uygulamasıdır.

Beşinci hafta kapsamında yalnızca frontend geliştirme, kullanıcı arayüzü tasarımı ve sayfalar arası navigasyon gerçekleştirilecektir. Veritabanı entegrasyonu, harici API bağlantıları ve gerçek kimlik doğrulama işlemleri mevcut kapsamın dışındadır.

## 2. Kullanılan Teknolojiler

- Python
- PyQt6
- Nesne Yönelimli Programlama (OOP)
- Qt Style Sheets (QSS)
- Git & GitHub

## 3. Kurulum

Gerekli kütüphaneleri yüklemek için:

```bash
pip install -r requirements.txt
```

Windows kullanıcıları için:

```bash
py -m pip install -r requirements.txt
```

Uygulamayı çalıştırmak için:

```bash
python main.py
```

Alternatif olarak:

```bash
py main.py
```

## 4. Proje Yapısı

| Dosya / Klasör | Görevi |
|---|---|
| `main.py` | Ana pencere ve navigasyon yönetimi |
| `styles.py` | Ortak tasarım sistemi |
| `components/` | Ortak arayüz bileşenleri |
| `pages/` | Uygulamanın yedi ekranı |
| `assets/` | İkonlar ve görsel kaynaklar |
| `tests/` | Test dosyaları |
| `requirements.txt` | Gerekli Python kütüphaneleri |
| `.gitignore` | GitHub'a yüklenmeyecek dosyalar |

## 5. Görev Dağılımı

| Görev | Sorumluluk | Branch |
|---|---|---|
| 1 | Giriş ekranı ve navigasyon | task1-login-navigation |
| 2 | Tasarım sistemi ve Preferences ekranları | task2-design-preferences |
| 3 | Başvurular ekranı | task3-applications |
| 4 | Mentor görüşmeleri ve mülakat ekranları | task4-interviews |
| 5 | Yönetici menüsü ve arayüz testleri | task5-admin-testing |

## 6. Tasarım Sistemi

**Tema:** Modern SaaS CRM — Koyu yan menü ve açık çalışma alanı

| Eleman | Renk |
|---|---|
| Yan menü | `#111827` |
| Yan menü hover | `#1E293B` |
| Ana renk | `#4F46E5` |
| Vurgu rengi | `#818CF8` |
| Arka plan | `#F8FAFC` |
| Kartlar | `#FFFFFF` |
| Kenarlık | `#E2E8F0` |
| Ana yazı | `#0F172A` |
| İkincil yazı | `#64748B` |

### Tasarım Standartları

- Yazı tipi: Segoe UI
- Başlangıç pencere boyutu: 1200 × 750 px
- Minimum pencere boyutu: 900 × 600 px
- Sidebar genişliği: 220 px
- Buton yüksekliği: 42 px
- Buton köşe yuvarlaklığı: 8 px
- Kart köşe yuvarlaklığı: 12 px
- Tutarlı boşluklar ve yazı boyutları
- Pencere boyutuna uyum sağlayan layout kullanımı
- Hover ve pressed efektleri
- İngilizce kullanıcı arayüzü

## 7. Navigasyon Sistemi

Uygulama, birden fazla ekranı tek pencere içerisinde yönetmek için `QStackedWidget` kullanmaktadır.

Her ekran `QWidget` sınıfından türetilir ve ana pencereyi controller olarak alır.

Başka bir sayfaya geçmek için:

```python
self.controller.show_page("applications")
```

Kullanıcı rolüne uygun Preferences ekranına dönmek için:

```python
self.controller.show_preferences()
```

Kullanılabilir sayfa isimleri:

- `login`
- `preferences`
- `preferences_admin`
- `applications`
- `mentor_interview`
- `interviews`
- `admin`

## 8. Ekip Çalışması Kuralları

- Her ekip üyesi kendi branch'inde çalışmalıdır.
- Doğrudan main branch'ine push yapılmamalıdır.
- Ortak tasarım sistemine uyulmalıdır.
- Sabit koordinatlar yerine layout kullanılmalıdır.
- Sayfa class'ları birbirinden bağımsız tutulmalıdır.
- Diğer ekip üyelerinin dosyaları iletişim kurulmadan değiştirilmemelidir.
- Anlaşılır commit mesajları kullanılmalıdır.
- Pull request oluşturmadan önce yapılan değişiklikler test edilmelidir.

## 9. Mevcut Proje Durumu

- [x] Proje iskeleti
- [x] Ortak renk paleti
- [x] Ana pencere
- [x] Temel sidebar
- [x] Temel header
- [x] Yedi ekranın temel class'ları
- [x] Temel sayfa navigasyonu
- [x] Temel arayüz rol kontrolü
- [ ] Giriş ekranı tasarımı
- [ ] Detaylı sayfa tasarımları
- [ ] Tablolar ve veri giriş alanları
- [ ] Nihai görsel tasarım
- [ ] Entegrasyon ve final testleri

Mevcut rol kontrolü yalnızca arayüzü test etmek amacıyla oluşturulmuştur. Gerçek kimlik doğrulama veya güvenlik sistemi değildir.

---

**Nexus CRM — Week 5 Capstone Project**