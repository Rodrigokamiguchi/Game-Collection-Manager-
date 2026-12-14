# 🎮 Game Collection Manager

<p align="center">
  <strong>Physical Video Game Collection Management System</strong>
</p>

<p align="center">
  A desktop application designed for video game collectors, combining collection management, data integration, and financial tracking in a centralized platform.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/PySide6-41CD52?style=for-the-badge&logo=qt&logoColor=white" />
  <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" />
  <img src="https://img.shields.io/badge/Version-2.4.0-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-In_Development-success?style=for-the-badge" />
</p>

---

## 📖 About the Project

**Game Collection Manager** is a desktop application developed to help collectors organize, manage, and monitor their physical video game collections across multiple generations of gaming consoles.

The project originated from a personal interest in video game collecting and evolved into a software solution that combines desktop development, relational databases, data integration, and user interface design.

Unlike traditional digital game libraries, Game Collection Manager focuses specifically on physical video game releases, including cartridges, CDs, DVDs, Blu-ray discs, and other physical media formats.

The application provides a centralized environment for managing acquired games, tracking collection progress, monitoring expenses, and organizing future purchases.

## 📊 Project Overview

<div align="center">

| Catalog Records | Gaming Platforms | Manufacturers | Version |
| :---: | :---: | :---: | :---: |
| **27,234** | **15** | **5** | **2.4.0** |

</div>

The catalog is continuously evolving as additional physical releases are identified, normalized, and validated.

## 📸 Application Preview

### Main Application

<p align="center">
  <img src="https://github.com/user-attachments/assets/b5b696cd-c465-4ada-93d1-25dd42579f7b" alt="Game Collection Manager - Application Overview" width="100%" />
</p>

### Collection Management Interface

<p align="center">
  <img src="https://github.com/user-attachments/assets/a8e0791a-c78b-4f43-a8a2-646461878a92" alt="Application Interface" width="32%" />
  <img src="https://github.com/user-attachments/assets/8bfffaf0-24aa-4cec-8cd0-c418eae4f781" alt="Collection Management" width="32%" />
  <img src="https://github.com/user-attachments/assets/9f25b73d-41f0-4fac-9cda-d1c0e043f9e6" alt="Game Management" width="32%" />
</p>

---

## ✨ Core Features

### 📊 Collection Dashboard

- Overview of the entire video game collection.
- Collection completion tracking.
- Statistics by manufacturer and gaming platform.
- Acquired and missing game indicators.
- Financial overview of the collection.

### 🎮 Game Management

- Physical video game registration.
- Game information editing.
- Search and filtering capabilities.
- Manufacturer and platform organization.
- Regional release information.
- Serial number management.
- Acquisition status tracking.

### 💰 Financial Management

- Purchase price registration.
- Total collection investment tracking.
- Financial monitoring of acquired games.

### ❤️ Wishlist Management

- Organization of desired games.
- Tracking of future acquisitions.
- Centralized management of collecting goals.

### 🗄️ Database and Catalog Management

- SQLite relational database.
- Automatic catalog initialization.
- External catalog import.
- Duplicate detection and prevention.
- Local data persistence.
- Database backup and restoration.

### 🖥️ User Experience

- Modern dark mode interface.
- Desktop application built with Qt.
- Organized navigation.
- Integrated search and filtering.
- Centralized collection management.

---

## 🕹️ Supported Gaming Platforms

### Sony PlayStation

![Sony](https://img.shields.io/badge/PlayStation-003791?style=for-the-badge&logo=playstation&logoColor=white)

- PlayStation (PS1)
- PlayStation 2
- PlayStation 3
- PlayStation 4
- PlayStation 5
- PlayStation Portable (PSP)
- PlayStation Vita

### Nintendo

![Nintendo](https://img.shields.io/badge/Nintendo-E60012?style=for-the-badge&logo=nintendo&logoColor=white)

- Nintendo GameCube
- Nintendo Wii

### Microsoft

![Xbox](https://img.shields.io/badge/Xbox-107C10?style=for-the-badge&logo=xbox&logoColor=white)

- Xbox
- Xbox 360

### SEGA

![SEGA](https://img.shields.io/badge/SEGA-0089CF?style=for-the-badge)

- Sega CD
- Sega Saturn
- Sega Dreamcast

### SNK

![SNK](https://img.shields.io/badge/SNK-005BAC?style=for-the-badge)

- Neo Geo CD

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PySide6 | Graphical user interface |
| Qt Framework | Desktop application components |
| SQLite | Relational database and persistence |
| SQL | Data manipulation and queries |
| JSON | Catalog storage and data exchange |
| Git | Software version control |
| GitHub | Source code hosting and collaboration |

## 🏗️ Application Architecture

The application is organized around four primary functional layers:

```mermaid
flowchart TD
    A[User Interface - PySide6]
    B[Application Logic - Python]
    C[Data Management - SQLite]
    D[External Catalogs - JSON]

    A <--> B
    B <--> C
    D --> B
```

### Presentation Layer

Responsible for the graphical interface, dashboards, forms, navigation, and user interactions.

### Application Layer

Responsible for collection management, business rules, data validation, filtering, and catalog processing.

### Data Layer

Responsible for database operations, data persistence, queries, and collection information management.

### Data Integration Layer

Responsible for importing, processing, and normalizing external game catalog records.

---

## ⚙️ Engineering Highlights

The development of this project involves several software engineering and data management concepts:

- Desktop application development.
- Relational database design.
- CRUD operations.
- SQL query development.
- Data extraction and transformation.
- Data integration and normalization.
- Duplicate record detection.
- Data validation.
- Database migration and persistence.
- Backup and recovery.
- Graphical user interface development.
- Software version control.

## 🔄 Data Processing Workflow

```mermaid
flowchart LR
    A[External Data Sources]
    B[Data Extraction]
    C[Normalization]
    D[Validation]
    E[Duplicate Detection]
    F[SQLite Database]
    G[Application Interface]

    A --> B --> C --> D --> E --> F --> G
```

The catalog processing workflow is designed to organize game metadata from different sources while reducing duplicate records and maintaining consistent information.

Physical media verification and catalog coverage remain ongoing development activities.

---

## 🚀 Getting Started

### Prerequisites

Before running the application, make sure you have:

- Python 3
- Git
- Windows operating system
- A Python version compatible with PySide6

### 1. Clone the repository

```bash
git clone https://github.com/Rodrigokamiguchi/Game-Collection-Manager-.git
```

### 2. Navigate to the project directory

```bash
cd Game-Collection-Manager-
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the application

```bash
python main.py
```

---

## 🗄️ Database Management

Game Collection Manager uses SQLite to provide local and persistent storage without requiring an external database server.

The application manages information such as:

| Data | Description |
|---|---|
| Game Title | Official or cataloged game name |
| Manufacturer | Gaming platform manufacturer |
| Platform | Associated gaming console |
| Region | Regional release information |
| Serial Number | Physical release identifier |
| Acquisition Status | Collection ownership information |
| Purchase Price | Amount paid for the game |
| Wishlist | Future acquisition status |
| Notes | Additional collection information |

Personal collection information is stored locally and should not be included in the public repository.

## 📚 Catalog Sources

The catalog is developed through the integration and normalization of video game metadata from multiple sources, including:

- [Redump](https://redump.info/)
- [Libretro Database](https://github.com/libretro/libretro-database)
- [PlayStation Titles](https://github.com/andshrew/PlayStation-Titles)
- [No-Intro](https://datomatic.no-intro.org/)

These sources support game identification, regional information, serial numbers, and catalog development.

The current catalog does not represent a complete worldwide database of physical video game releases. Third-party data remains subject to its respective licensing and redistribution terms.

---

## 🗺️ Development Roadmap

### Completed Features

- [x] Desktop graphical interface
- [x] SQLite database integration
- [x] Physical game collection management
- [x] Collection dashboard
- [x] Manufacturer and platform filtering
- [x] Game search
- [x] Wishlist management
- [x] Financial tracking
- [x] Catalog import
- [x] Duplicate prevention
- [x] Automatic catalog initialization
- [x] Database backup and restoration
- [x] Dark mode interface

### Planned Features

- [ ] Complete worldwide physical game catalog
- [ ] Additional gaming platforms
- [ ] Game cover gallery
- [ ] Barcode scanning
- [ ] Advanced collection analytics
- [ ] Interactive charts
- [ ] Upcoming physical release calendar
- [ ] Export to PDF, Excel, and CSV
- [ ] Cloud synchronization
- [ ] Multi-language support
- [ ] Windows executable and installer
- [ ] Automated testing
- [ ] Continuous integration

---

## 🤝 Contributing

Contributions, suggestions, bug reports, and feature requests are welcome.

To contribute:

1. Fork the repository.
2. Create a new feature branch.
3. Implement your changes.
4. Commit your changes.
5. Push your branch.
6. Open a pull request.

You can also use the GitHub Issues section to report bugs or suggest improvements.

## ⚠️ Disclaimer

Game Collection Manager is an independent software project developed for video game collection management.

This project is not affiliated with Sony, Nintendo, Microsoft, SEGA, SNK, or any other video game manufacturer.

All trademarks, game titles, and intellectual property belong to their respective owners.

The application does not distribute ROMs, game files, BIOS files, or copyrighted game content.

---

## 👨‍💻 About the Developer

### Rodrigo Kamiguchi

Computer Science graduate with a professional interest in software development, data engineering, database management, automation, and cybersecurity.

This project represents the practical application of software engineering and data management concepts to a real-world collection management problem.

<p align="left">
  <a href="https://github.com/Rodrigokamiguchi">
    <img src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white" />
  </a>
  <a href="https://www.linkedin.com/in/kamiguchi/">
    <img src="https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white" />
  </a>
</p>

---

<p align="center">
  <strong>Game Collection Manager</strong>
</p>

<p align="center">
  Developed by Rodrigo Kamiguchi
</p>

<p align="center">
  Built with Python, technology, and a passion for video games.
</p>

<p align="center">
  ⭐ If you find this project interesting, consider starring the repository.
</p>
