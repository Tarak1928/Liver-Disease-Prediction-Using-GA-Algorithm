/*
SQLyog Community v13.1.1 (64 bit)
MySQL - 5.5.29 : Database - liver_ai
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`liver_ai` /*!40100 DEFAULT CHARACTER SET latin1 */;

USE `liver_ai`;

/*Table structure for table `predictions` */

DROP TABLE IF EXISTS `predictions`;

CREATE TABLE `predictions` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(50) DEFAULT NULL,
  `image_path` varchar(255) DEFAULT NULL,
  `prediction` varchar(100) DEFAULT NULL,
  `confidence` float DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=30 DEFAULT CHARSET=latin1;

/*Data for the table `predictions` */

insert  into `predictions`(`id`,`username`,`image_path`,`prediction`,`confidence`,`created_at`) values 
(1,'aravind','static/uploads\\Healthy_0001.jpg','Healthy',99.09,'2025-12-18 12:37:03'),
(2,'aravind','static/uploads\\Healthy_0001.jpg','Healthy',99.09,'2025-12-18 12:42:29'),
(3,'aravind','static/uploads/HCC_0001.jpg','Hepatocellular_Carcino',100,'2025-12-18 12:50:28'),
(4,'aravind','static/uploads/Hemangioma_0021.jpg','Hepatocellular_Carcino',97.67,'2025-12-18 12:50:46'),
(5,'aravind','static/uploads/AS_0001.jpg','Angiosarcoma',94.99,'2025-12-18 12:51:03'),
(6,'aravind','static/uploads/Hemangioma_0001.jpg','Hemangioma',66.93,'2025-12-18 12:55:43'),
(7,'aravind','static/uploads/Hemangioma_0001.jpg','Hemangioma',66.93,'2025-12-18 13:05:14'),
(8,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 13:05:41'),
(9,'aravind','static/uploads/AS_0001.jpg','Angiosarcoma',94.99,'2025-12-18 13:06:02'),
(10,'aravind','static/uploads/HCC_0069.jpg','Hepatocellular_Carcino',100,'2025-12-18 13:06:18'),
(11,'aravind','static/uploads/Hemangioma_0002.jpg','Hemangioma',59.35,'2025-12-18 13:23:47'),
(12,'aravind','static/uploads/Hemangioma_0002.jpg','Hemangioma',59.35,'2025-12-18 13:32:33'),
(13,'aravind','static/uploads/Hemangioma_0002.jpg','Hemangioma',59.35,'2025-12-18 13:32:40'),
(14,'aravind','static/uploads/CC_0001.jpg','Cholangiocarcinoma',100,'2025-12-18 14:00:54'),
(15,'aravind','static/uploads/CC_0001.jpg','Cholangiocarcinoma',100,'2025-12-18 14:01:58'),
(16,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:02:40'),
(17,'aravind','static/uploads/Hemangioma_0021.jpg','Hepatocellular_Carcino',97.67,'2025-12-18 14:03:04'),
(18,'aravind','static/uploads/HCC_0001.jpg','Hepatocellular_Carcino',100,'2025-12-18 14:04:20'),
(19,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:04:48'),
(20,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:06:00'),
(21,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:07:34'),
(22,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:09:30'),
(23,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:10:37'),
(24,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:11:35'),
(25,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:12:43'),
(26,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:12:55'),
(27,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:13:21'),
(28,'aravind','static/uploads/Hemangioma_0002.jpg','Hemangioma',59.35,'2025-12-18 14:20:10'),
(29,'aravind','static/uploads/Healthy_0001.jpg','Healthy',99.09,'2025-12-18 14:32:02');

/*Table structure for table `users` */

DROP TABLE IF EXISTS `users`;

CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `full_name` varchar(100) DEFAULT NULL,
  `username` varchar(50) DEFAULT NULL,
  `email` varchar(100) DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `gender` varchar(10) DEFAULT NULL,
  `age` int(11) DEFAULT NULL,
  `password` varchar(100) DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=latin1;

/*Data for the table `users` */

insert  into `users`(`id`,`full_name`,`username`,`email`,`phone`,`gender`,`age`,`password`) values 
(1,'aravind','aravind','aravind@gmail.com','987898878','Male',33,'aravind');

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
