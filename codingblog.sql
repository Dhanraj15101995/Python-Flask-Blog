-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Dec 11, 2025 at 12:03 PM
-- Server version: 10.4.27-MariaDB
-- PHP Version: 7.4.33

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `codingblog`
--

-- --------------------------------------------------------

--
-- Table structure for table `abouts`
--

CREATE TABLE `abouts` (
  `sno` int(11) NOT NULL,
  `title` text NOT NULL,
  `sub_title` text NOT NULL,
  `content` text NOT NULL,
  `img_file` varchar(500) DEFAULT NULL,
  `created_date` datetime DEFAULT current_timestamp(),
  `updated_date` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `abouts`
--

INSERT INTO `abouts` (`sno`, `title`, `sub_title`, `content`, `img_file`, `created_date`, `updated_date`) VALUES
(1, 'About Me', 'This is what I do.', 'Hi my name is Dhanraj and I create new website using flask.', 'about-bg.jpg', '2025-11-19 14:19:04', '2025-11-19 14:19:04');

-- --------------------------------------------------------

--
-- Table structure for table `contacts`
--

CREATE TABLE `contacts` (
  `sno` int(11) NOT NULL,
  `name` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `phone_num` varchar(50) NOT NULL,
  `msg` text NOT NULL,
  `created_date` datetime DEFAULT current_timestamp(),
  `updated_date` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `contacts`
--

INSERT INTO `contacts` (`sno`, `name`, `email`, `phone_num`, `msg`, `created_date`, `updated_date`) VALUES
(1, 'asdffg', 'mjj@gmail.com', '9632587410', 'Fill out the form below to send me', '2025-11-17 13:12:37', '2025-12-09 16:50:13'),
(2, 'Dhanraj', 'dk@gmail.com', '9632854100', 'Hi Dhanraj', '2025-11-18 11:40:57', '2025-12-09 16:50:13'),
(3, 'Dhanraj', 'dk@gmail.com', '9632854100', 'Hi Dhanraj', '2025-11-18 11:41:37', '2025-12-09 16:50:13'),
(4, 'DK', 'dh@gmail.com', '9632587410', 'Hi DK', '2025-11-18 11:43:29', '2025-12-09 16:50:13'),
(5, 'Ashish Kamurti', 'ashish@gmail.com', '9874563210', 'Hi, Ashish Kamurti', '2025-11-18 11:51:14', '2025-12-09 16:50:13'),
(6, 'Aashu', 'aashu@gmail.com', '7896541230', 'Hi, Aashu', '2025-11-18 11:54:09', '2025-12-09 16:50:13'),
(7, 'Dhanraj Kamurti', 'ashish@gmail.com', '9632587410', 'Hi Dhanraj', '2025-11-18 15:19:49', '2025-12-09 16:50:13'),
(8, 'Dhanraj', 'ashish@gmail.com', '9874563210', 'Hi Dhanraj', '2025-11-18 15:38:13', '2025-12-09 16:50:13'),
(9, 'Dhanraj', 'ashish@gmail.com', '9874563210', 'Hi Dhanraj', '2025-11-18 15:48:27', '2025-12-09 16:50:13'),
(10, 'Dhanraj', 'ashish@gmail.com', '9874563210', 'Hi Dhanraj', '2025-11-18 15:48:32', '2025-12-09 16:50:13'),
(11, 'Ashish', 'dj@gmail.com', '9874563210', 'Hi Ashish', '2025-11-18 15:51:35', '2025-12-09 16:50:13'),
(12, 'Dhanraj Kamurti', 'ashish@gmail.com', '9874563210', 'Hi Dhanraj How are you?', '2025-11-18 16:22:27', '2025-12-09 16:50:13'),
(13, 'Aasawari Kamurti', 'Aasawari@gmail.com', '7896541230', 'Hi Aasawari How are you?', '2025-11-18 16:24:20', '2025-12-09 16:50:13'),
(14, 'Aasawari Kamurti', 'Aasawari@gmail.com', '7896541230', 'Hi Aasawari How are you?', '2025-11-18 16:30:12', '2025-12-09 16:50:13'),
(15, 'Dsdg', 'sf@gmail.com', '9874653210', 'daffhjgjmghj', '2025-11-18 16:30:41', '2025-12-09 16:50:13'),
(16, 'dsfgh', 'adfgh@gmail.com', '9874563210', 'sdfgjmhm', '2025-11-18 16:34:06', '2025-12-09 16:50:13'),
(17, 'fghjk', 'asdbfb@gmail.com', '98456321200', 'sdefffffffffffffb', '2025-11-18 16:37:16', '2025-12-09 16:50:13'),
(19, 'Disha Kamurti', 'disha@gmail.com', '9874563210', 'Hi Disha How are you?', '2025-11-18 16:39:50', '2025-12-09 16:50:13'),
(20, 'Disha Kamurti', 'disha@gmail.com', '9874563210', 'Hi Disha How are you?', '2025-11-18 16:40:36', '2025-12-09 16:50:13'),
(21, 'sfdsfs', 'adsadas@gmail.com', '9874563210', 'efreregreg', '2025-11-18 16:45:51', '2025-12-09 16:50:13'),
(22, 'dfdgdg', 'dvdv@gmail.com', '9874563210', 'dcdscdsc', '2025-11-18 16:47:02', '2025-12-09 16:50:13'),
(23, 'Dhanraj', 'dk@gmail.com', '9874563210', 'Hi Dhanraj', '2025-11-19 14:51:26', '2025-12-09 16:50:13'),
(26, 'Admin', 'admin@gmail.com', '7896541230', 'Hello guys...', '2025-12-09 16:41:19', '2025-12-09 16:50:13'),
(27, 'Dhanraj', 'Dk@gmail.com', '8796541230', 'Hi Admin...', '2025-12-09 16:45:30', '2025-12-09 16:50:13'),
(28, 'Pornima', 'pornima@gmail.com', '9874563210', 'Hello Pornima', '2025-12-09 16:48:11', '2025-12-09 16:50:13');

-- --------------------------------------------------------

--
-- Table structure for table `posts`
--

CREATE TABLE `posts` (
  `sno` int(11) NOT NULL,
  `title` text NOT NULL,
  `sub_title` text NOT NULL,
  `slug` varchar(50) NOT NULL,
  `content` text NOT NULL,
  `img_file` varchar(500) NOT NULL,
  `posted_by` varchar(50) NOT NULL DEFAULT 'Admin',
  `created_date` datetime DEFAULT current_timestamp(),
  `updated_date` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `posts`
--

INSERT INTO `posts` (`sno`, `title`, `sub_title`, `slug`, `content`, `img_file`, `posted_by`, `created_date`, `updated_date`) VALUES
(2, 'This is second post', ' This is second post', 'second-post', 'Inspired by her relationship with the charity founder Simon Konecki, who Adele dated for seven years and married in 2018, the song speaks of forgiveness and details the crucial point in a courtship of determining whether one\'s partner is willing to put in the work to make it succeed.', 'about-bg.jpg', 'Admin', '2025-11-19 16:56:08', '2025-11-19 16:56:08'),
(3, 'This is third post', 'This is third post', 'third-post', 'Music critics praised Adele\'s vocal performance, though some thought it was too loud and criticised some of the production choices. It reached number one in Israel and the top ten in Poland, Belgium and Iceland and gained Platinum or higher certifications in Canada, Mexico and the United Kingdom.', 'home-bg.jpg', 'Admin', '2025-11-19 16:58:14', '2025-11-19 16:58:14'),
(4, 'This is fourth post', 'This is fourth post', 'fourth-post', 'Grey-headed honeyeater	\r\nThe grey-headed honeyeater (Ptilotula keartlandi) is a species of bird in the honeyeater family, Meliphagidae. It is endemic to Australia, where it has an extensive range covering much of the central arid and semi-arid areas of the continent.', 'about-bg.jpg', 'Admin', '2025-11-19 16:59:17', '2025-11-19 16:59:17'),
(16, 'cc', 'vv', 'dvdv', 'vv', 'vv', 'Admin', '2025-12-09 17:24:38', '2025-12-09 17:33:09'),
(17, 'jkhkk', 'hkh', 'gjjg', 'gjgj', 'fghf', 'Admin', '2025-12-09 17:26:14', NULL),
(18, 'svsv', '', '', 'csv', '', 'Admin', '2025-12-09 17:27:36', NULL),
(19, 'vdv', '', '', 'vbv', '', 'Admin', '2025-12-09 17:28:35', NULL),
(20, 'sv db', 'vbdb', 'bfb', 'bb', 'dbb', 'Admin', '2025-12-09 17:29:05', NULL),
(21, 'csc', 'vxv', 'xvvv', 'xvxv', 'cz', 'Admin', '2025-12-09 17:30:10', NULL),
(22, 'ssc', 'vv', 'dvdv', 'dvdv', 'v', 'Admin', '2025-12-09 17:35:01', NULL),
(23, 'sas', '', '', 'adad', '', 'Admin', '2025-12-09 17:40:21', NULL),
(24, 'vbgrtb', 'gvdgv', 'gg-gdg', 'grgg', 'ghrh.png', 'Admin', '2025-12-09 17:46:47', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `profiles`
--

CREATE TABLE `profiles` (
  `sno` int(11) NOT NULL,
  `name` varchar(100) DEFAULT NULL,
  `old_img_file` varchar(500) NOT NULL,
  `new_img_file` varchar(500) NOT NULL,
  `created_date` datetime NOT NULL DEFAULT current_timestamp(),
  `updated_date` datetime NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `profiles`
--

INSERT INTO `profiles` (`sno`, `name`, `old_img_file`, `new_img_file`, `created_date`, `updated_date`) VALUES
(1, 'Dhanraj Kamurti', 'undraw_profile.svg', 'IMG-20250816-WA0001.jpg', '2025-12-10 15:41:03', '2025-12-11 16:05:45');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `abouts`
--
ALTER TABLE `abouts`
  ADD PRIMARY KEY (`sno`);

--
-- Indexes for table `contacts`
--
ALTER TABLE `contacts`
  ADD PRIMARY KEY (`sno`);

--
-- Indexes for table `posts`
--
ALTER TABLE `posts`
  ADD PRIMARY KEY (`sno`);

--
-- Indexes for table `profiles`
--
ALTER TABLE `profiles`
  ADD PRIMARY KEY (`sno`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `abouts`
--
ALTER TABLE `abouts`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `contacts`
--
ALTER TABLE `contacts`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=29;

--
-- AUTO_INCREMENT for table `posts`
--
ALTER TABLE `posts`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- AUTO_INCREMENT for table `profiles`
--
ALTER TABLE `profiles`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
