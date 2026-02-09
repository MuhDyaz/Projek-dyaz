<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Profil Kelas - XII IPA 1</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }

        :root {
            --primary-color: #2c3e50;
            --secondary-color: #3498db;
            --accent-color: #e74c3c;
            --light-color: #ecf0f1;
            --dark-color: #2c3e50;
        }

        body {
            background-color: #f5f7fa;
            color: #333;
            line-height: 1.6;
        }

        header {
            background: linear-gradient(135deg, var(--primary-color), var(--secondary-color));
            color: white;
            padding: 2rem 1rem;
            text-align: center;
            box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
        }

        .header-content {
            max-width: 1200px;
            margin: 0 auto;
        }

        h1 {
            font-size: 2.5rem;
            margin-bottom: 0.5rem;
        }

        .subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-bottom: 1.5rem;
        }

        .class-info {
            display: flex;
            justify-content: center;
            gap: 2rem;
            flex-wrap: wrap;
            margin-top: 1rem;
        }

        .info-item {
            background-color: rgba(255, 255, 255, 0.1);
            padding: 0.5rem 1.5rem;
            border-radius: 20px;
            font-size: 0.9rem;
        }

        .container {
            max-width: 1200px;
            margin: 2rem auto;
            padding: 0 1rem;
        }

        .intro {
            background-color: white;
            padding: 2rem;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
            margin-bottom: 2rem;
            text-align: center;
        }

        .intro p {
            max-width: 800px;
            margin: 0 auto;
            font-size: 1.1rem;
            color: #555;
        }

        .section-title {
            text-align: center;
            margin: 2rem 0;
            color: var(--primary-color);
            font-size: 2rem;
            position: relative;
        }

        .section-title:after {
            content: '';
            position: absolute;
            width: 100px;
            height: 4px;
            background-color: var(--secondary-color);
            bottom: -10px;
            left: 50%;
            transform: translateX(-50%);
            border-radius: 2px;
        }

        .filter-buttons {
            display: flex;
            justify-content: center;
            gap: 1rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }

        .filter-btn {
            padding: 0.5rem 1.5rem;
            background-color: white;
            border: 2px solid var(--secondary-color);
            color: var(--secondary-color);
            border-radius: 30px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
        }

        .filter-btn:hover, .filter-btn.active {
            background-color: var(--secondary-color);
            color: white;
        }

        .students-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 2rem;
            margin-bottom: 3rem;
        }

        .student-card {
            background-color: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.08);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }

        .student-card:hover {
            transform: translateY(-10px);
            box-shadow: 0 15px 30px rgba(0, 0, 0, 0.15);
        }

        .student-img {
            height: 250px;
            overflow: hidden;
        }

        .student-img img {
            width: 100%;
            height: 100%;
            object-fit: cover;
            transition: transform 0.5s ease;
        }

        .student-card:hover .student-img img {
            transform: scale(1.05);
        }

        .student-info {
            padding: 1.5rem;
        }

        .student-name {
            font-size: 1.4rem;
            color: var(--primary-color);
            margin-bottom: 0.5rem;
        }

        .student-nickname {
            color: var(--accent-color);
            font-weight: 600;
            margin-bottom: 0.5rem;
        }

        .student-role {
            display: inline-block;
            background-color: #e8f4fc;
            color: var(--secondary-color);
            padding: 0.3rem 0.8rem;
            border-radius: 20px;
            font-size: 0.8rem;
            margin-bottom: 1rem;
        }

        .student-bio {
            color: #666;
            font-size: 0.95rem;
            margin-bottom: 1rem;
            height: 80px;
            overflow: hidden;
        }

        .student-hobbies {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            margin-top: 1rem;
        }

        .hobby-tag {
            background-color: #f2f2f2;
            padding: 0.3rem 0.8rem;
            border-radius: 15px;
            font-size: 0.8rem;
            color: #555;
        }

        footer {
            background-color: var(--primary-color);
            color: white;
            text-align: center;
            padding: 2rem;
            margin-top: 3rem;
        }

        .footer-content {
            max-width: 1200px;
            margin: 0 auto;
        }

        .social-icons {
            display: flex;
            justify-content: center;
            gap: 1.5rem;
            margin: 1.5rem 0;
        }

        .social-icons a {
            color: white;
            font-size: 1.5rem;
            transition: color 0.3s ease;
        }

        .social-icons a:hover {
            color: var(--secondary-color);
        }

        .copyright {
            margin-top: 1rem;
            font-size: 0.9rem;
            opacity: 0.8;
        }

        @media (max-width: 768px) {
            .students-grid {
                grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
                gap: 1.5rem;
            }
            
            h1 {
                font-size: 2rem;
            }
            
            .section-title {
                font-size: 1.7rem;
            }
        }

        @media (max-width: 480px) {
            .students-grid {
                grid-template-columns: 1fr;
            }
            
            .filter-buttons {
                flex-direction: column;
                align-items: center;
            }
            
            .filter-btn {
                width: 80%;
            }
        }
    </style>
</head>
<body>
    <header>
        <div class="header-content">
            <h1><i class="fas fa-users"></i> Profil Kelas XII.2 F2A </h1>
            <p class="subtitle">Angkatan 2023/2024 - SMA Negeri 1 Baubau</p>
            <div class="class-info">
                <div class="info-item"><i class="fas fa-user-graduate"></i> 34 Siswa</div>
                <div class="info-item"><i class="fas fa-chalkboard-teacher"></i> Wali Kelas: Samaran S.ag</div>
                <div class="info-item"><i class="fas fa-star"></i> Motto: "Ilmu tanpa amal seperti pohon tanpa buah"</div>
            </div>
        </div>
    </header>

    <main class="container">
        <section class="intro">
            <h2>Selamat Datang di Profil Kelas Kami</h2>
            <p>Kami adalah keluarga XII.2 F2A yang terdiri dari 34 siswa dengan berbagai bakat, minat, dan prestasi. Website ini dibuat untuk memperkenalkan anggota kelas kami secara lengkap. Silakan jelajahi profil teman-teman kami!</p>
        </section>

        <h2 class="section-title">Profil Anggota Kelas</h2>
        
        <div class="filter-buttons">
            <button class="filter-btn active" data-filter="all">Semua</button>
            <button class="filter-btn" data-filter="pengurus">Pengurus Kelas</button>
            <button class="filter-btn" data-filter="olahraga">Tim Olahraga</button>
            <button class="filter-btn" data-filter="seni">Klub Seni</button>
            <button class="filter-btn" data-filter="sains">Klub Sains</button>
        </div>

        <div class="students-grid" id="studentsContainer">
            <!-- Data siswa akan dimuat di sini oleh JavaScript -->
        </div>
    </main>

    <footer>
        <div class="footer-content">
            <h3>XII.2 F2A - Keluarga Besar</h3>
            <p>"Bersama dalam perbedaan, kuat dalam kebersamaan"</p>
            <div class="social-icons">
                <a href="#"><i class="fab fa-instagram"></i></a>
                <a href="#"><i class="fab fa-twitter"></i></a>
                <a href="#"><i class="fab fa-facebook"></i></a>
                <a href="#"><i class="fab fa-youtube"></i></a>
            </div>
            <p class="copyright">© 2024 Profil Kelas XII IPA 1. Semua hak dilindungi.</p>
        </div>
    </footer>

    <script>
        // Data siswa (bisa diganti dengan data teman-temanmu)
        const students = [
            {
                id: 1,
                name: "Juanda Abizar",
                nickname: "Engor",
                role: "Ketua Kelas",
                category: ["pengurus"],
                bio: "Siswa aktif yang bertanggung jawab. Senang memimpin dan organisasi. Pernah menjadi juara 1 lomba debat tingkat provinsi.",
                hobbies: ["Mobile Legends", "Membaca", "Genshin Impact"],
                img: "https://images.unsplash.com/photo-1494790108755-2616b612b786?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 2,
                name: "Andi Pratama",
                nickname: "Andi",
                role: "Wakil Ketua",
                category: ["pengurus", "olahraga"],
                bio: "Atlet basket sekolah. Rajin dan disiplin. Bercita-cita menjadi insinyur dan atlet nasional.",
                hobbies: ["Basket", "Matematika", "Game"],
                img: "https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 3,
                name: "Sari Dewi",
                nickname: "Sari",
                role: "Sekretaris",
                category: ["pengurus", "seni"],
                bio: "Pianis handal dan penulis puisi. Sangat teliti dan kreatif. Puisi-puisinya pernah dimuat di koran lokal.",
                hobbies: ["Piano", "Menulis", "Melukis"],
                img: "https://images.unsplash.com/photo-1544005313-94ddf0286df2?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 4,
                name: "Budi Santoso",
                nickname: "Budi",
                role: "Bendahara",
                category: ["pengurus", "sains"],
                bio: "Juara Olimpiade Matematika tingkat kota. Sangat baik dalam mengelola keuangan. Hobi bermain catur.",
                hobbies: ["Matematika", "Catur", "Koding"],
                img: "https://images.unsplash.com/photo-1506794778202-cad84cf45f1d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 5,
                name: "Maya Indah",
                nickname: "Maya",
                role: "Anggota",
                category: ["seni"],
                bio: "Penari tradisional dan penyanyi. Aktif di ekstrakurikuler seni budaya. Pernah mewakili sekolah di festival budaya nasional.",
                hobbies: ["Menari", "Menyanyi", "Memasak"],
                img: "https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 6,
                name: "Rudi Hartono",
                nickname: "Rudi",
                role: "Kapten Futsal",
                category: ["olahraga"],
                bio: "Kapten tim futsal sekolah. Energik dan motivator yang baik. Bermimpi menjadi atlet profesional.",
                hobbies: ["Futsal", "Sepak Bola", "Berenang"],
                img: "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 7,
                name: "Dewi Lestari",
                nickname: "Dewi",
                role: "Anggota",
                category: ["sains"],
                bio: "Pecinta biologi dan lingkungan. Aktif di klub sains dan pencinta alam. Ingin menjadi peneliti lingkungan.",
                hobbies: ["Hiking", "Fotografi Alam", "Membaca"],
                img: "https://images.unsplash.com/photo-1534751516642-a1af1ef26a56?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            },
            {
                id: 8,
                name: "Joko Widodo",
                nickname: "Joko",
                role: "Anggota",
                category: ["olahraga"],
                bio: "Atlet lari jarak pendek. Juara 2 lomba lari 100m tingkat kota. Disiplin dan selalu tepat waktu.",
                hobbies: ["Lari", "Bulu Tangkis", "Musik"],
                img: "https://images.unsplash.com/photo-1500648767791-00dcc994a43e?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=300&q=80"
            }
        ];

        // Fungsi untuk menampilkan siswa
        function displayStudents(filter = 'all') {
            const container = document.getElementById('studentsContainer');
            container.innerHTML = '';
            
            const filteredStudents = filter === 'all' 
                ? students 
                : students.filter(student => student.category.includes(filter));
            
            filteredStudents.forEach(student => {
                const studentCard = document.createElement('div');
                studentCard.className = 'student-card';
                
                studentCard.innerHTML = `
                    <div class="student-img">
                        <img src="${student.img}" alt="${student.name}">
                    </div>
                    <div class="student-info">
                        <h3 class="student-name">${student.name}</h3>
                        <p class="student-nickname">"${student.nickname}"</p>
                        <span class="student-role">${student.role}</span>
                        <p class="student-bio">${student.bio}</p>
                        <div class="student-hobbies">
                            ${student.hobbies.map(hobby => `<span class="hobby-tag">${hobby}</span>`).join('')}
                        </div>
                    </div>
                `;
                
                container.appendChild(studentCard);
            });
        }

        // Inisialisasi tampilan semua siswa
        document.addEventListener('DOMContentLoaded', () => {
            displayStudents();
            
            // Event listener untuk filter
            document.querySelectorAll('.filter-btn').forEach(button => {
                button.addEventListener('click', () => {
                    // Hapus kelas active dari semua tombol
                    document.querySelectorAll('.filter-btn').forEach(btn => {
                        btn.classList.remove('active');
                    });
                    
                    // Tambah kelas active ke tombol yang diklik
                    button.classList.add('active');
                    
                    // Filter siswa berdasarkan kategori
                    const filter = button.getAttribute('data-filter');
                    displayStudents(filter);
                });
            });
        });
    </script>
</body>
</html>