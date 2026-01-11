-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 11, 2026 at 04:40 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `db_palapa`
--

-- --------------------------------------------------------

--
-- Table structure for table `detail_tindakan`
--

CREATE TABLE `detail_tindakan` (
  `IdDetail` int(11) NOT NULL,
  `tindakan_id` int(11) DEFAULT NULL,
  `keterangan` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `detail_tindakan`
--

INSERT INTO `detail_tindakan` (`IdDetail`, `tindakan_id`, `keterangan`) VALUES
(1, 1, 'Sudah koordinasi dengan teknisi ISP, akan diperbaiki besok'),
(2, 2, 'Sudah koordinasi dengan provider ISP, signal booster akan dipasang minggu depan. Status pengaduan diubah jadi Selesai.'),
(3, 3, 'Bukti transfer sudah diverifikasi, status pembayaran updated di sistem.');

-- --------------------------------------------------------

--
-- Table structure for table `divisi`
--

CREATE TABLE `divisi` (
  `IdDivisi` int(11) NOT NULL,
  `nama` varchar(50) NOT NULL,
  `deskripsi` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `divisi`
--

INSERT INTO `divisi` (`IdDivisi`, `nama`, `deskripsi`) VALUES
(1, 'Akademik', 'Bagian yang menangani urusan perkuliahan, kurikulum, dan jadwal.'),
(2, 'Keuangan', 'Bagian pembayaran UKT, beasiswa, dan tagihan'),
(3, 'Fasilitas', 'Pengelolaan gedung, lab, WiFi, dan sarana kampus'),
(4, 'Pelecehan', 'Menangani masalah terkait pelecehan seksual'),
(5, 'Tambahan', 'Percobaan saja');

-- --------------------------------------------------------

--
-- Table structure for table `pengaduan`
--

CREATE TABLE `pengaduan` (
  `IdPengaduan` int(11) NOT NULL,
  `divisi_id` int(11) DEFAULT NULL,
  `tanggal` date DEFAULT NULL,
  `keterangan` text DEFAULT NULL,
  `status` enum('Pending','Diproses','Selesai') DEFAULT 'Pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `pengaduan`
--

INSERT INTO `pengaduan` (`IdPengaduan`, `divisi_id`, `tanggal`, `keterangan`, `status`) VALUES
(1, 4, '2026-01-04', 'Terjadi kasus pelecehan terhadapa anak dibawah umur 17 tahun', 'Pending'),
(2, 1, '2026-01-06', 'Internet lambat di lab', 'Diproses'),
(3, 1, '2026-01-06', '\"Jadwal kuliah semester genap sering berubah mendadak tanpa pemberitahuan resmi.\"', 'Pending'),
(4, 2, '2026-01-06', 'Pembayaran UKT semester ini terlambat dikonfirmasi', 'Selesai'),
(5, 3, '2026-01-06', 'WiFi di lab komputer sering putus', 'Selesai');

-- --------------------------------------------------------

--
-- Table structure for table `tindakan`
--

CREATE TABLE `tindakan` (
  `IdTindakan` int(11) NOT NULL,
  `pengaduan_id` int(11) DEFAULT NULL,
  `tanggal` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `tindakan`
--

INSERT INTO `tindakan` (`IdTindakan`, `pengaduan_id`, `tanggal`) VALUES
(1, 2, '2026-01-06'),
(2, 5, '2026-01-07'),
(3, 4, '2026-01-08');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `detail_tindakan`
--
ALTER TABLE `detail_tindakan`
  ADD PRIMARY KEY (`IdDetail`),
  ADD KEY `tindakan_id` (`tindakan_id`);

--
-- Indexes for table `divisi`
--
ALTER TABLE `divisi`
  ADD PRIMARY KEY (`IdDivisi`);

--
-- Indexes for table `pengaduan`
--
ALTER TABLE `pengaduan`
  ADD PRIMARY KEY (`IdPengaduan`),
  ADD KEY `divisi_id` (`divisi_id`);

--
-- Indexes for table `tindakan`
--
ALTER TABLE `tindakan`
  ADD PRIMARY KEY (`IdTindakan`),
  ADD KEY `pengaduan_id` (`pengaduan_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `detail_tindakan`
--
ALTER TABLE `detail_tindakan`
  MODIFY `IdDetail` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `divisi`
--
ALTER TABLE `divisi`
  MODIFY `IdDivisi` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `pengaduan`
--
ALTER TABLE `pengaduan`
  MODIFY `IdPengaduan` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `tindakan`
--
ALTER TABLE `tindakan`
  MODIFY `IdTindakan` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `detail_tindakan`
--
ALTER TABLE `detail_tindakan`
  ADD CONSTRAINT `detail_tindakan_ibfk_1` FOREIGN KEY (`tindakan_id`) REFERENCES `tindakan` (`IdTindakan`) ON DELETE CASCADE;

--
-- Constraints for table `pengaduan`
--
ALTER TABLE `pengaduan`
  ADD CONSTRAINT `pengaduan_ibfk_1` FOREIGN KEY (`divisi_id`) REFERENCES `divisi` (`IdDivisi`) ON DELETE SET NULL;

--
-- Constraints for table `tindakan`
--
ALTER TABLE `tindakan`
  ADD CONSTRAINT `tindakan_ibfk_1` FOREIGN KEY (`pengaduan_id`) REFERENCES `pengaduan` (`IdPengaduan`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
