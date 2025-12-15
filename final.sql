CREATE DATABASE  IF NOT EXISTS `mydb` /*!40100 DEFAULT CHARACTER SET utf8mb3 */ /*!80016 DEFAULT ENCRYPTION='N' */;
USE `mydb`;
-- MySQL dump 10.13  Distrib 8.0.43, for macos15 (arm64)
--
-- Host: 178.154.204.143    Database: mydb
-- ------------------------------------------------------
-- Server version	8.0.43

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `cities`
--

DROP TABLE IF EXISTS `cities`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `cities` (
  `id` int NOT NULL AUTO_INCREMENT,
  `city_name` varchar(100) NOT NULL,
  `region_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `region_id` (`region_id`),
  CONSTRAINT `cities_ibfk_1` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `cities`
--

LOCK TABLES `cities` WRITE;
/*!40000 ALTER TABLE `cities` DISABLE KEYS */;
INSERT INTO `cities` VALUES (1,'Sterlitamak',1),(2,'Ufa',1),(3,'Kazan',2),(4,'Cheboksary',3),(5,'Perm',6),(6,'Ekaterinburg',12),(7,'Chelyabinsk',8),(8,'Omsk',11),(9,'Novosibirsk',11),(10,'Vladivostok',15);
/*!40000 ALTER TABLE `cities` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `customers`
--

DROP TABLE IF EXISTS `customers`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `customers` (
  `id` int NOT NULL,
  `name` varchar(45) DEFAULT NULL,
  `phone` varchar(45) DEFAULT NULL,
  `company_name` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `customers`
--

LOCK TABLES `customers` WRITE;
/*!40000 ALTER TABLE `customers` DISABLE KEYS */;
INSERT INTO `customers` VALUES (1,'Смирнов Владимир Петрович','+79171112233','ООО \"СтеклоПром\"'),(2,'Козлова Марина Сергеевна','+79273334455','АО \"ХимРеактив\"'),(3,'Николаев Игорь Владимирович','+79178885566','ООО \"МоющиеСредства\"'),(4,'Белова Татьяна Александровна','+79519997788','ЗАО \"ЦеллюлозПром\"'),(5,'Григорьев Максим Иванович','+79276663344','ООО \"МеталлургХим\"'),(6,'Павлова Светлана Николаевна','+79174445566','АО \"БумПром\"'),(7,'Романов Артем Дмитриевич','+79512228899','ООО \"ТекстильХим\"'),(8,'Васильева Екатерина Олеговна','+79277778899','ЗАО \"СтройХимикат\"'),(9,'Захаров Денис Сергеевич','+79173339900','ООО \"ФармаХим\"'),(10,'Михайлова Ирина Павловна','+79519994477','АО \"ПищеваяХимия\"'),(11,'Antonov Pavel Yurievich','+79177778866','OOO \"KhimExport\"'),(12,'Lebedeva Anna Konstantinovna','+79513335577','AO \"PromReagent\"'),(13,'Makarov Alexey Viktorovich','+79276669944','ZAO \"TekhnologiyaPlus\"'),(14,'Solovyeva Marina Petrovna','+79174448822','OOO \"EcoChemical\"'),(15,'Egorov Dmitriy Andreevich','+79519992266','AO \"IndustriyaKhim\"'),(20,'Gromov Nikolay Petrovich','+79178885544','OOO \"MetallKhim\"'),(21,'Stepanova Olga Vladimirovna','+79273339966','ZAO \"EcoProduction\"'),(27,'Sidorov Alexey Konstantinovich','+79261234567','OOO \"TestTriggerCompany\"'),(28,'Petrova Marina Igorevna','+79267778899','ZAO \"ErrorTestCompany\"'),(610,'Тестов Иван Петрович','+79991234567','ООО \"ТестПром-1\"');
/*!40000 ALTER TABLE `customers` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `delivery_routes_summary`
--

DROP TABLE IF EXISTS `delivery_routes_summary`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `delivery_routes_summary` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_id` int DEFAULT NULL,
  `mining_source_id` int DEFAULT NULL,
  `mining_source_name` varchar(100) DEFAULT NULL,
  `mining_city_name` varchar(100) DEFAULT NULL,
  `production_location_id` int DEFAULT NULL,
  `production_location_name` varchar(100) DEFAULT NULL,
  `production_city_name` varchar(100) DEFAULT NULL,
  `production_capacity` int DEFAULT NULL,
  `storage_capacity` int DEFAULT NULL,
  `storage_days` int DEFAULT NULL,
  `storage_days_max` int DEFAULT NULL,
  `distance_mining_to_production` int DEFAULT NULL,
  `distance_production_to_delivery` int DEFAULT NULL,
  `total_distance_km` int DEFAULT NULL,
  `stage1_transport_type` varchar(45) DEFAULT NULL,
  `stage1_trucks_count` int DEFAULT NULL,
  `stage1_train_cars_count` int DEFAULT NULL,
  `stage1_hours` float DEFAULT NULL,
  `stage2_transport_type` varchar(45) DEFAULT NULL,
  `stage2_trucks_count` int DEFAULT NULL,
  `stage2_train_cars_count` int DEFAULT NULL,
  `stage2_hours` float DEFAULT NULL,
  `delivery_city_name` varchar(100) DEFAULT NULL,
  `total_hours` float DEFAULT NULL,
  `total_delivery_days` int DEFAULT NULL,
  `full_route` text,
  `created_at` datetime DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=12 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `delivery_routes_summary`
--

LOCK TABLES `delivery_routes_summary` WRITE;
/*!40000 ALTER TABLE `delivery_routes_summary` DISABLE KEYS */;
INSERT INTO `delivery_routes_summary` VALUES (11,610,1,'Bashkirskiy izvestnyak','Sterlitamak',1,'Стерлитамакский содовый завод','Sterlitamak',1200,6000,2,45,15,0,15,'truck',40,0,0.2,'rail',0,12,0,'Kazan',48.2,3,'Bashkirskiy izvestnyak (Sterlitamak) -> [15km] -> Стерлитамакский содовый завод [2d] -> [0km] -> Kazan','2025-12-14 17:35:46');
/*!40000 ALTER TABLE `delivery_routes_summary` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `enviromental_standards`
--

DROP TABLE IF EXISTS `enviromental_standards`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `enviromental_standards` (
  `id` int NOT NULL,
  `description` varchar(45) DEFAULT NULL,
  `LinkToFile` varchar(45) DEFAULT NULL,
  `region_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `region_id` (`region_id`),
  CONSTRAINT `enviromental_standards_ibfk_1` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `enviromental_standards`
--

LOCK TABLES `enviromental_standards` WRITE;
/*!40000 ALTER TABLE `enviromental_standards` DISABLE KEYS */;
INSERT INTO `enviromental_standards` VALUES (1,'ПДК выбросов CO2','/docs/env/pdk_co2_emissions.pdf',1),(2,'Нормы сброса сточных вод','/docs/env/wastewater_standards.pdf',2),(3,'Утилизация твердых отходов','/docs/env/solid_waste_disposal.pdf',3),(4,'Выбросы аммиака NH3','/docs/env/ammonia_emission_limits.pdf',4),(5,'Содержание хлоридов в стоках','/docs/env/chloride_wastewater_norms.pdf',5),(6,'Пылевые выбросы известковых печей','/docs/env/dust_emission_kilns.pdf',6),(7,'Требования к водопотреблению','/docs/env/water_consumption_standards.pdf',7),(8,'Нормы шумового воздействия','/docs/env/noise_pollution_limits.pdf',8),(9,'Рекультивация площадок','/docs/env/land_reclamation_standard.pdf',9),(10,'Системы очистки газовых выбросов','/docs/env/gas_cleaning_systems.pdf',10),(11,'Kontrol vybrosov SO2','/docs/env/so2_control_standards.pdf',11),(12,'Ochistka promyshlennyh stokov','/docs/env/industrial_water_treatment.pdf',12),(13,'Utilizaciya osadkov','/docs/env/sludge_disposal_norms.pdf',13),(14,'Monitoring kachestva vozduha','/docs/env/air_quality_monitoring.pdf',14),(15,'Energoeffektivnost proizvodstva','/docs/env/energy_efficiency_standard.pdf',15);
/*!40000 ALTER TABLE `enviromental_standards` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `enviromental_standards_allowed_methods`
--

DROP TABLE IF EXISTS `enviromental_standards_allowed_methods`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `enviromental_standards_allowed_methods` (
  `enviromental_standards_id` int NOT NULL,
  `method_id` int NOT NULL,
  PRIMARY KEY (`enviromental_standards_id`,`method_id`),
  KEY `method_id` (`method_id`),
  CONSTRAINT `enviromental_standards_allowed_methods_ibfk_1` FOREIGN KEY (`enviromental_standards_id`) REFERENCES `enviromental_standards` (`id`),
  CONSTRAINT `enviromental_standards_allowed_methods_ibfk_2` FOREIGN KEY (`method_id`) REFERENCES `method` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `enviromental_standards_allowed_methods`
--

LOCK TABLES `enviromental_standards_allowed_methods` WRITE;
/*!40000 ALTER TABLE `enviromental_standards_allowed_methods` DISABLE KEYS */;
INSERT INTO `enviromental_standards_allowed_methods` VALUES (1,1),(3,1),(5,1),(8,1),(11,1),(15,1),(1,2),(2,2),(5,2),(7,2),(10,2),(2,3),(4,3),(9,3),(12,3),(6,4),(8,4),(12,4),(3,5),(6,5),(10,5),(14,5),(1,6),(2,6),(6,6),(11,6),(3,7),(7,7),(13,7),(4,8),(8,8),(13,8),(1,9),(5,9),(9,9),(14,9),(3,10),(9,10),(15,10),(2,11),(10,11),(15,11),(4,12),(11,12),(5,13),(12,13),(6,14),(13,14),(7,15),(14,15);
/*!40000 ALTER TABLE `enviromental_standards_allowed_methods` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `location`
--

DROP TABLE IF EXISTS `location`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `location` (
  `id` int NOT NULL,
  `location_name` varchar(45) DEFAULT NULL,
  `address` varchar(50) DEFAULT NULL,
  `area_size` int DEFAULT NULL,
  `region_id` int NOT NULL,
  `statuses_id` int DEFAULT NULL,
  `production_capacity` int DEFAULT '1000' COMMENT 'Производственная мощность т/день',
  `storage_capacity` int DEFAULT '5000' COMMENT 'Складская емкость в тоннах',
  `storage_days_max` int DEFAULT '30' COMMENT 'Максимальные дни хранения',
  PRIMARY KEY (`id`),
  KEY `fk_location_region_idx` (`region_id`),
  KEY `statuses_id` (`statuses_id`),
  CONSTRAINT `fk_location_region` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`),
  CONSTRAINT `location_ibfk_1` FOREIGN KEY (`statuses_id`) REFERENCES `statuses` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `location`
--

LOCK TABLES `location` WRITE;
/*!40000 ALTER TABLE `location` DISABLE KEYS */;
INSERT INTO `location` VALUES (1,'Стерлитамакский содовый завод','г. Стерлитамак, ул. Промышленная, 15',45000,1,1,1200,6000,45),(2,'Башкирская содовая компания','г. Уфа, Индустриальное шоссе, 22',38000,1,1,1000,5000,30),(3,'Казанский химкомбинат содовый цех','г. Казань, ул. Химическая, 8',52000,2,2,1500,7500,40),(4,'Чебоксарский содовый комплекс','г. Чебоксары, пр. Химиков, 44',41000,3,1,1100,5500,35),(5,'Йошкар-Олинский содовый завод','г. Йошкар-Ола, ул. Заводская, 12',29000,4,4,800,4000,25),(6,'Саранский содовый производство','г. Саранск, ул. Индустриальная, 7',35000,5,3,950,4750,28),(7,'Пермский содовый комбинат','г. Пермь, ул. Содовая, 18',48000,6,1,1300,6500,42),(8,'Оренбургский содовый завод','г. Оренбург, ул. Производственная, 25',39000,7,6,1050,5250,32),(9,'Челябинский содовый цех','г. Челябинск, ул. Химиков, 33',43000,8,1,1150,5750,38),(10,'Самарская содовая фабрика','г. Самара, пр. Заводской, 55',31000,9,9,850,4250,27),(11,'Krasnoyarskiy sodovyy zavod','g. Krasnoyarsk, ul. Zavodskaya, 45',46000,11,11,1250,6250,44),(12,'Uralskiy sodovyy kombinat','g. Ekaterinburg, pr. Himikov, 88',54000,12,1,1250,6250,44),(13,'Donskoy sodovyy kompleks','g. Rostov-na-Donu, ul. Promyshlennaya, 12',37000,13,12,1250,6250,44),(14,'Volzhskiy sodovyy zavod','g. Nizhniy Novgorod, ul. Sodovaya, 7',42000,14,1,1250,6250,44),(15,'Stalingradskiy himkombinat','g. Volgograd, pr. Leninskiy, 65',49000,15,13,1250,6250,44);
/*!40000 ALTER TABLE `location` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `method`
--

DROP TABLE IF EXISTS `method`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `method` (
  `id` int NOT NULL,
  `name` varchar(45) DEFAULT NULL,
  `efficiency` float DEFAULT NULL,
  `raw_materials` json DEFAULT NULL,
  `eco_damage` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `method`
--

LOCK TABLES `method` WRITE;
/*!40000 ALTER TABLE `method` DISABLE KEYS */;
INSERT INTO `method` VALUES (1,'Аммиачный метод Сольве',94.5,'{\"salt\": \"1.2т\", \"ammonia\": \"0.05т\", \"limestone\": \"1т\"}','Средний'),(2,'Модифицированный метод Сольве',96.2,'{\"salt\": \"1.15т\", \"ammonia\": \"0.04т\", \"limestone\": \"0.95т\"}','Низкий'),(3,'Электрохимический метод',89.7,'{\"electricity\": \"850кВт\", \"salt_solution\": \"2т\"}','Низкий'),(4,'Карбонизационный метод',91.3,'{\"coke\": \"0.3т\", \"salt\": \"1.25т\", \"limestone\": \"1.1т\"}','Высокий'),(5,'Метод двойной карбонизации',93.8,'{\"CO2\": \"0.8т\", \"salt\": \"1.18т\", \"limestone\": \"1т\"}','Средний'),(6,'Усовершенствованный аммиачный',95.1,'{\"salt\": \"1.2т\", \"ammonia\": \"0.045т\", \"limestone\": \"0.98т\"}','Низкий'),(7,'Комбинированный Сольве-электролиз',92.4,'{\"salt\": \"1.22т\", \"limestone\": \"1т\", \"electricity\": \"400кВт\"}','Средний'),(8,'Метод прямой карбонизации рассола',88.9,'{\"CO2\": \"0.85т\", \"lime\": \"0.5т\", \"salt\": \"1.3т\"}','Средний'),(9,'Циклический аммиачный процесс',94,'{\"salt\": \"1.17т\", \"ammonia\": \"0.042т\", \"limestone\": \"0.96т\"}','Низкий'),(10,'Метод мокрой карбонизации',90.5,'{\"salt\": \"1.28т\", \"water\": \"3т\", \"limestone\": \"1.05т\"}','Средний'),(11,'Metod Hou s regeneraciey',95.8,'{\"salt\": \"1.16t\", \"ammonia\": \"0.038t\", \"limestone\": \"0.92t\"}','Nizkiy'),(12,'Ionoobmennyy metod',87.3,'{\"resin\": \"0.05t\", \"salt_solution\": \"2.2t\"}','Ochen nizkiy'),(13,'Membrannyy elektroliz',90.8,'{\"salt\": \"1.35t\", \"membranes\": \"0.01t\", \"electricity\": \"920kWh\"}','Nizkiy'),(14,'Metod sukhoy karbonizacii',89.2,'{\"coal\": \"0.35t\", \"salt\": \"1.27t\", \"limestone\": \"1.08t\"}','Sredniy'),(15,'Kataliticheskiy metod Solvay',96.7,'{\"salt\": \"1.13t\", \"catalyst\": \"0.002t\", \"limestone\": \"0.9t\"}','Nizkiy');
/*!40000 ALTER TABLE `method` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `mining_sources`
--

DROP TABLE IF EXISTS `mining_sources`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `mining_sources` (
  `id` int NOT NULL AUTO_INCREMENT,
  `source_name` varchar(100) NOT NULL,
  `source_type` varchar(45) DEFAULT NULL,
  `city_id` int DEFAULT NULL,
  `region_id` int DEFAULT NULL,
  `daily_capacity` int DEFAULT NULL,
  `reserves` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `city_id` (`city_id`),
  KEY `region_id` (`region_id`),
  CONSTRAINT `mining_sources_ibfk_1` FOREIGN KEY (`city_id`) REFERENCES `cities` (`id`),
  CONSTRAINT `mining_sources_ibfk_2` FOREIGN KEY (`region_id`) REFERENCES `region` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `mining_sources`
--

LOCK TABLES `mining_sources` WRITE;
/*!40000 ALTER TABLE `mining_sources` DISABLE KEYS */;
INSERT INTO `mining_sources` VALUES (1,'Bashkirskiy izvestnyak','limestone',1,1,10000,5000000),(2,'Permskaya sol','salt',5,6,8000,3000000),(3,'Uralskiy kombinat','combined',6,12,12000,8000000),(4,'Kazanskoe mestorozhdenie','combined',3,2,9000,4000000),(5,'Sibirskaya dobyvcha','combined',9,11,15000,10000000);
/*!40000 ALTER TABLE `mining_sources` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `mining_to_production`
--

DROP TABLE IF EXISTS `mining_to_production`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `mining_to_production` (
  `id` int NOT NULL AUTO_INCREMENT,
  `mining_source_id` int DEFAULT NULL,
  `production_location_id` int DEFAULT NULL,
  `distance_km` int DEFAULT NULL,
  `transport_type` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `mining_source_id` (`mining_source_id`),
  KEY `production_location_id` (`production_location_id`),
  CONSTRAINT `mining_to_production_ibfk_1` FOREIGN KEY (`mining_source_id`) REFERENCES `mining_sources` (`id`),
  CONSTRAINT `mining_to_production_ibfk_2` FOREIGN KEY (`production_location_id`) REFERENCES `location` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `mining_to_production`
--

LOCK TABLES `mining_to_production` WRITE;
/*!40000 ALTER TABLE `mining_to_production` DISABLE KEYS */;
INSERT INTO `mining_to_production` VALUES (1,1,1,15,'truck'),(2,1,2,120,'rail'),(3,2,7,25,'truck'),(4,2,1,580,'rail'),(5,3,12,35,'truck'),(6,3,9,210,'rail'),(7,4,3,20,'truck'),(8,4,4,320,'rail'),(9,5,11,45,'truck'),(10,5,9,1850,'rail');
/*!40000 ALTER TABLE `mining_to_production` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `order_information`
--

DROP TABLE IF EXISTS `order_information`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `order_information` (
  `customers_id` int NOT NULL,
  `required_volume` varchar(45) DEFAULT NULL,
  `deadline` datetime DEFAULT NULL,
  `quality_standards` json DEFAULT NULL,
  `region_name` varchar(50) DEFAULT NULL,
  `delivery_city_id` int DEFAULT NULL,
  `delivery_date` date DEFAULT NULL,
  `order_status` varchar(45) DEFAULT 'new',
  PRIMARY KEY (`customers_id`),
  KEY `fk_order_information_customers1_idx` (`customers_id`),
  KEY `delivery_city_id` (`delivery_city_id`),
  CONSTRAINT `fk_order_information_customers1` FOREIGN KEY (`customers_id`) REFERENCES `customers` (`id`),
  CONSTRAINT `order_information_ibfk_1` FOREIGN KEY (`delivery_city_id`) REFERENCES `cities` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `order_information`
--

LOCK TABLES `order_information` WRITE;
/*!40000 ALTER TABLE `order_information` DISABLE KEYS */;
INSERT INTO `order_information` VALUES (1,'500','2024-03-15 00:00:00','{\"purity\": \"99.2%\", \"density\": \"2.53\", \"moisture\": \"0.2%\"}',NULL,NULL,NULL,'new'),(2,'750','2024-04-20 00:00:00','{\"pH\": \"11.3\", \"purity\": \"99.5%\", \"particle_size\": \"0.2mm\"}',NULL,NULL,NULL,'new'),(3,'1200','2024-02-28 00:00:00','{\"purity\": \"98.8%\", \"whiteness\": \"92%\", \"bulk_density\": \"1.0\"}',NULL,NULL,NULL,'new'),(4,'300','2024-05-10 00:00:00','{\"purity\": \"99.0%\", \"moisture\": \"0.3%\", \"iron_content\": \"0.001%\"}',NULL,NULL,NULL,'new'),(5,'950','2024-06-15 00:00:00','{\"purity\": \"99.3%\", \"density\": \"2.54\", \"solubility\": \"high\"}',NULL,NULL,NULL,'new'),(6,'600','2024-03-30 00:00:00','{\"pH\": \"11.4\", \"purity\": \"98.9%\", \"particle_size\": \"0.15mm\"}',NULL,NULL,NULL,'new'),(7,'850','2024-04-25 00:00:00','{\"purity\": \"99.1%\", \"moisture\": \"0.25%\", \"bulk_density\": \"1.1\"}',NULL,NULL,NULL,'new'),(8,'1100','2024-05-20 00:00:00','{\"purity\": \"99.4%\", \"whiteness\": \"95%\", \"iron_content\": \"0.0008%\"}',NULL,NULL,NULL,'new'),(9,'400','2024-07-10 00:00:00','{\"purity\": \"99.6%\", \"density\": \"2.55\", \"particle_size\": \"0.18mm\"}',NULL,NULL,NULL,'new'),(10,'700','2024-06-30 00:00:00','{\"pH\": \"11.5\", \"purity\": \"99.0%\", \"moisture\": \"0.28%\"}',NULL,NULL,NULL,'new'),(11,'880','2024-08-15 00:00:00','{\"pH\": \"11.6\", \"purity\": \"99.7%\", \"density\": \"2.56\"}',NULL,NULL,NULL,'new'),(12,'650','2024-09-20 00:00:00','{\"purity\": \"98.7%\", \"moisture\": \"0.22%\", \"bulk_density\": \"1.05\"}',NULL,NULL,NULL,'new'),(13,'1050','2024-07-25 00:00:00','{\"purity\": \"99.3%\", \"whiteness\": \"94%\", \"particle_size\": \"0.17mm\"}',NULL,NULL,NULL,'new'),(14,'450','2024-10-10 00:00:00','{\"purity\": \"99.1%\", \"solubility\": \"high\", \"iron_content\": \"0.0009%\"}',NULL,NULL,NULL,'new'),(15,'920','2024-08-30 00:00:00','{\"purity\": \"99.4%\", \"density\": \"2.54\", \"moisture\": \"0.26%\"}',NULL,NULL,NULL,'new'),(20,'1100','2025-02-15 00:00:00','{\"purity\": \"98.8%\", \"method_required\": \"4\"}',NULL,NULL,NULL,'new'),(21,'750','2025-03-20 00:00:00','{\"purity\": \"99.5%\", \"method_required\": \"14\"}',NULL,NULL,NULL,'new'),(27,'850','2025-10-15 00:00:00','{\"purity\": \"99.5%\", \"density\": \"2.55\"}','Ресублика Башкортостан',NULL,NULL,'new'),(610,'800','2025-10-15 00:00:00','{\"purity\": \"99.3%\", \"density\": \"2.54\"}','Ресублика Башкортостан',3,'2025-10-04','new');
/*!40000 ALTER TABLE `order_information` ENABLE KEYS */;
UNLOCK TABLES;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`mysql`@`%`*/ /*!50003 TRIGGER `auto_calculate_delivery_route` AFTER INSERT ON `order_information` FOR EACH ROW BEGIN
    IF NEW.delivery_city_id IS NOT NULL THEN
        CALL calculate_delivery_logistics(NEW.customers_id);
    END IF;
END */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
/*!50003 CREATE*/ /*!50017 DEFINER=`mysql`@`%`*/ /*!50003 TRIGGER `check_region_on_order` AFTER INSERT ON `order_information` FOR EACH ROW begin
    declare v_region_id int default null;
    declare v_region_count int default 0;
    
    -- Проверяем только если указан регион
    if new.region_name is not null and new.region_name != '' then
        
        -- Ищем регион
        select id, 1 
        into v_region_id, v_region_count
        from region
        where region_name = new.region_name
        limit 1;
        
        -- Если регион не найден - ошибка
        if v_region_count = 0 or v_region_id is null then
            signal sqlstate '45000' 
            set message_text = 'Region not found';
        end if;
        
        -- Сохраняем статус проверки
        insert into trigger_region_check_results 
            (customers_id, requested_region, status, message)
        values 
            (new.customers_id, new.region_name, 'SUCCESS', 'Region available');
        
        insert into trigger_allowed_methods 
            (customers_id, region_id, method_name, efficiency)
        select 
            new.customers_id,
            v_region_id,
            method_name,
            efficiency
        from (
            select distinct
                m.name as method_name,
                m.efficiency,
                row_number() over (
                    partition by m.id 
                    order by m.efficiency desc
                ) as rn,
                rank() over (
                    order by m.efficiency desc
                ) as efficiency_rank,
                dense_rank() over (
                    order by m.efficiency desc
                ) as efficiency_dense_rank
            from method m
            inner join enviromental_standards_allowed_methods esam 
                on m.id = esam.method_id
            inner join enviromental_standards es 
                on esam.enviromental_standards_id = es.id
            where es.region_id = v_region_id
        ) as ranked_methods
        where rn = 1
        order by efficiency desc;
        
    end if;
end */;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;

--
-- Table structure for table `production_batch`
--

DROP TABLE IF EXISTS `production_batch`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `production_batch` (
  `id` int NOT NULL AUTO_INCREMENT,
  `order_id` int DEFAULT NULL,
  `mining_source_id` int DEFAULT NULL,
  `production_location_id` int DEFAULT NULL,
  `method_id` int DEFAULT NULL,
  `volume_input` int DEFAULT NULL,
  `volume_output` int DEFAULT NULL,
  `production_date` date DEFAULT NULL,
  `storage_days` int DEFAULT NULL,
  `batch_status` varchar(45) DEFAULT NULL,
  `quality_result` json DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `order_id` (`order_id`),
  KEY `mining_source_id` (`mining_source_id`),
  KEY `production_location_id` (`production_location_id`),
  KEY `method_id` (`method_id`),
  CONSTRAINT `production_batch_ibfk_1` FOREIGN KEY (`order_id`) REFERENCES `order_information` (`customers_id`),
  CONSTRAINT `production_batch_ibfk_2` FOREIGN KEY (`mining_source_id`) REFERENCES `mining_sources` (`id`),
  CONSTRAINT `production_batch_ibfk_3` FOREIGN KEY (`production_location_id`) REFERENCES `location` (`id`),
  CONSTRAINT `production_batch_ibfk_4` FOREIGN KEY (`method_id`) REFERENCES `method` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=37 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `production_batch`
--

LOCK TABLES `production_batch` WRITE;
/*!40000 ALTER TABLE `production_batch` DISABLE KEYS */;
INSERT INTO `production_batch` VALUES (1,1,1,1,1,500,500,'2024-03-15',12,'completed','{\"date\": \"2024-03-10\", \"yield\": \"98%\", \"status\": \"Выполнено\"}'),(2,2,4,3,2,750,750,'2024-04-20',8,'completed','{\"status\": \"В производстве\", \"expected\": \"2024-04-18\", \"progress\": \"65%\"}'),(3,3,2,7,1,1200,1200,'2024-02-28',7,'completed','{\"date\": \"2024-02-20\", \"yield\": \"99.5%\", \"status\": \"Завершено\"}'),(4,4,1,4,3,300,300,'2024-05-10',8,'completed','{\"status\": \"На складе\", \"quality\": \"Соответствует\", \"quantity\": \"300т\"}'),(5,5,5,9,2,950,950,'2024-06-15',5,'completed','{\"status\": \"В производстве\", \"expected\": \"2024-06-10\", \"progress\": \"45%\"}'),(6,6,1,2,1,600,600,'2024-03-30',6,'completed','{\"date\": \"2024-03-25\", \"yield\": \"97.8%\", \"status\": \"Отгружено\"}'),(7,7,1,8,3,850,850,'2024-04-25',10,'completed','{\"eta\": \"2024-04-20\", \"status\": \"Контроль качества\", \"tests_passed\": \"8/10\"}'),(8,8,1,1,2,1100,1100,'2024-05-20',8,'completed','{\"date\": \"2024-05-15\", \"yield\": \"99.2%\", \"status\": \"Выполнено\"}'),(9,9,1,5,1,400,400,'2024-07-10',14,'completed','{\"packed\": \"320т\", \"status\": \"Упаковка\", \"remaining\": \"80т\"}'),(10,10,1,10,3,700,700,'2024-06-30',12,'completed','{\"status\": \"Готово к отправке\", \"quantity\": \"700т\", \"departure\": \"2024-06-28\"}'),(11,11,3,12,1,880,880,'2024-08-15',12,'completed','{\"status\": \"V proizvodstve\", \"expected\": \"2024-08-10\", \"progress\": \"55%\"}'),(12,12,1,14,3,650,650,'2024-09-20',12,'completed','{\"eta\": \"2024-09-18\", \"status\": \"Kontrol kachestva\", \"tests_passed\": \"7/10\"}'),(13,13,1,11,2,1050,1050,'2024-07-25',7,'completed','{\"packed\": \"850t\", \"status\": \"Upakovka\", \"remaining\": \"200t\"}'),(14,14,1,13,1,450,450,'2024-10-10',6,'completed','{\"status\": \"Planirovanie\", \"duration\": \"30days\", \"start_date\": \"2024-09-01\"}'),(15,15,1,15,2,920,920,'2024-08-30',14,'completed','{\"date\": \"2024-08-25\", \"yield\": \"98.5%\", \"status\": \"Vypolneno\"}'),(16,20,1,1,4,1100,1100,'2025-02-15',9,'completed','{\"reason\": \"method_not_allowed\", \"status\": \"Nesootvetstvie\"}'),(17,21,4,3,14,750,750,'2025-03-20',10,'completed','{\"reason\": \"eco_standards_violation\", \"status\": \"Nesootvetstvie\"}'),(32,1,1,1,1,550,500,'2024-03-10',5,'ready','{\"purity\": \"99.2%\", \"approved\": true, \"test_date\": \"2024-03-12\"}'),(33,2,4,3,2,800,750,'2024-04-15',5,'ready','{\"purity\": \"99.5%\", \"approved\": true, \"test_date\": \"2024-04-17\"}'),(34,3,2,7,1,1280,1200,'2024-02-23',5,'delivered','{\"purity\": \"98.8%\", \"approved\": true, \"test_date\": \"2024-02-25\"}'),(35,4,1,4,3,320,300,'2024-05-05',5,'ready','{\"purity\": \"99.0%\", \"approved\": true, \"test_date\": \"2024-05-07\"}'),(36,5,5,9,2,1010,950,'2024-06-10',5,'in_production','{\"status\": \"in_process\", \"expected\": \"2024-06-12\"}');
/*!40000 ALTER TABLE `production_batch` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `region`
--

DROP TABLE IF EXISTS `region`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `region` (
  `id` int NOT NULL,
  `region_name` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `region`
--

LOCK TABLES `region` WRITE;
/*!40000 ALTER TABLE `region` DISABLE KEYS */;
INSERT INTO `region` VALUES (1,'Ресублика Башкортостан'),(2,'Ресублика Татарстан'),(3,'Ресублика Чувашия'),(4,'Ресублика Марий Эл'),(5,'Ресублика Мордовия'),(6,'Пермский край'),(7,'Оренбургская область'),(8,'Челябинская область'),(9,'Самарская область'),(10,'Ульяновская область'),(11,'Krasnoyarskiy kray'),(12,'Sverdlovskaya oblast'),(13,'Rostovskaya oblast'),(14,'Nizhegorodskaya oblast'),(15,'Volgogradskaya oblast');
/*!40000 ALTER TABLE `region` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `routes`
--

DROP TABLE IF EXISTS `routes`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `routes` (
  `id` int NOT NULL AUTO_INCREMENT,
  `from_city_id` int DEFAULT NULL,
  `to_city_id` int DEFAULT NULL,
  `distance_km` int DEFAULT NULL,
  `transport_type` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `from_city_id` (`from_city_id`),
  KEY `to_city_id` (`to_city_id`),
  CONSTRAINT `routes_ibfk_1` FOREIGN KEY (`from_city_id`) REFERENCES `cities` (`id`),
  CONSTRAINT `routes_ibfk_2` FOREIGN KEY (`to_city_id`) REFERENCES `cities` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=29 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `routes`
--

LOCK TABLES `routes` WRITE;
/*!40000 ALTER TABLE `routes` DISABLE KEYS */;
INSERT INTO `routes` VALUES (6,1,5,900,'rail'),(7,1,6,1100,'rail'),(8,3,5,700,'rail'),(9,3,6,900,'rail'),(10,5,6,300,'rail'),(11,6,7,210,'rail'),(12,6,8,1550,'rail'),(13,7,8,1400,'rail'),(14,8,9,650,'rail'),(17,2,5,850,'rail'),(18,2,6,1050,'rail'),(19,7,9,2050,'rail'),(20,4,5,600,'rail'),(22,9,10,4200,'rail'),(23,5,10,6200,'rail'),(24,6,10,5800,'rail'),(25,7,10,6900,'rail'),(26,8,10,5500,'rail'),(27,1,2,780,'auto'),(28,2,3,1000,'rail');
/*!40000 ALTER TABLE `routes` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `statuses`
--

DROP TABLE IF EXISTS `statuses`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `statuses` (
  `id` int NOT NULL AUTO_INCREMENT,
  `status` varchar(45) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=16 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `statuses`
--

LOCK TABLES `statuses` WRITE;
/*!40000 ALTER TABLE `statuses` DISABLE KEYS */;
INSERT INTO `statuses` VALUES (1,'Действующее производство'),(2,'На реконструкции'),(3,'Проектирование'),(4,'Строительство'),(5,'Приостановлено'),(6,'Модернизация'),(7,'Резерв'),(8,'Тестовая эксплуатация'),(9,'Готово к запуску'),(10,'На консервации'),(11,'Planirovanie'),(12,'Soglasovanie'),(13,'Licenzirovanie'),(14,'Opytno-promyshlennaya ekspluataciya'),(15,'Vyvedenie iz ekspluatacii');
/*!40000 ALTER TABLE `statuses` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `transportation_plan`
--

DROP TABLE IF EXISTS `transportation_plan`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `transportation_plan` (
  `id` int NOT NULL AUTO_INCREMENT,
  `batch_id` int DEFAULT NULL,
  `stage` varchar(45) DEFAULT NULL,
  `from_point_id` int DEFAULT NULL,
  `to_point_id` int DEFAULT NULL,
  `distance_km` int DEFAULT NULL,
  `transport_type` varchar(45) DEFAULT NULL,
  `volume` int DEFAULT NULL,
  `trucks_count` int DEFAULT NULL,
  `train_cars_count` int DEFAULT NULL,
  `estimated_hours` float DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `batch_id` (`batch_id`),
  CONSTRAINT `transportation_plan_ibfk_1` FOREIGN KEY (`batch_id`) REFERENCES `production_batch` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `transportation_plan`
--

LOCK TABLES `transportation_plan` WRITE;
/*!40000 ALTER TABLE `transportation_plan` DISABLE KEYS */;
/*!40000 ALTER TABLE `transportation_plan` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `trigger_allowed_methods`
--

DROP TABLE IF EXISTS `trigger_allowed_methods`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `trigger_allowed_methods` (
  `id` int NOT NULL AUTO_INCREMENT,
  `customers_id` int DEFAULT NULL,
  `region_id` int DEFAULT NULL,
  `method_name` varchar(45) DEFAULT NULL,
  `efficiency` float DEFAULT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=93 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `trigger_allowed_methods`
--

LOCK TABLES `trigger_allowed_methods` WRITE;
/*!40000 ALTER TABLE `trigger_allowed_methods` DISABLE KEYS */;
INSERT INTO `trigger_allowed_methods` VALUES (79,27,1,'Модифицированный метод Сольве',96.2),(80,27,1,'Усовершенствованный аммиачный',95.1),(81,27,1,'Аммиачный метод Сольве',94.5),(82,27,1,'Циклический аммиачный процесс',94),(86,610,1,'Модифицированный метод Сольве',96.2),(87,610,1,'Усовершенствованный аммиачный',95.1),(88,610,1,'Аммиачный метод Сольве',94.5),(89,610,1,'Циклический аммиачный процесс',94);
/*!40000 ALTER TABLE `trigger_allowed_methods` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `trigger_region_check_results`
--

DROP TABLE IF EXISTS `trigger_region_check_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `trigger_region_check_results` (
  `id` int NOT NULL AUTO_INCREMENT,
  `customers_id` int DEFAULT NULL,
  `requested_region` varchar(50) DEFAULT NULL,
  `status` varchar(50) DEFAULT NULL,
  `message` text,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb3;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `trigger_region_check_results`
--

LOCK TABLES `trigger_region_check_results` WRITE;
/*!40000 ALTER TABLE `trigger_region_check_results` DISABLE KEYS */;
INSERT INTO `trigger_region_check_results` VALUES (15,27,'Ресублика Башкортостан','SUCCESS','Region available'),(16,610,'Ресублика Башкортостан','SUCCESS','Region available');
/*!40000 ALTER TABLE `trigger_region_check_results` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Dumping routines for database 'mydb'
--
/*!50003 DROP PROCEDURE IF EXISTS `calculate_delivery_logistics` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION' */ ;
DELIMITER ;;
CREATE DEFINER=`mysql`@`%` PROCEDURE `calculate_delivery_logistics`(in p_order_id int)
begin
    declare v_customer_id int;
    declare v_required_volume int;
    declare v_delivery_city_id int;
    declare v_delivery_city_name varchar(100);
    
    -- Константы
    declare c_truck_capacity int default 20;
    declare c_train_car_capacity int default 70;
    declare c_truck_speed int default 80;
    declare c_train_speed int default 60;
    
    -- Получаем данные заказа
    select customers_id, required_volume, delivery_city_id
    into v_customer_id, v_required_volume, v_delivery_city_id
    from order_information 
    where customers_id = p_order_id;
    
    if v_delivery_city_id is null then
        signal sqlstate '45000' set message_text = 'delivery_city_id not specified';
    end if;
    
    select city_name into v_delivery_city_name
    from cities 
    where id = v_delivery_city_id;
    
    delete from delivery_routes_summary where order_id = p_order_id;

    
    insert into delivery_routes_summary (
        id, order_id, 
        mining_source_id, mining_source_name, mining_city_name,
        production_location_id, production_location_name, production_city_name,
        production_capacity, storage_capacity, storage_days, storage_days_max,
        distance_mining_to_production, distance_production_to_delivery, total_distance_km,
        stage1_transport_type, stage1_trucks_count, stage1_train_cars_count, stage1_hours,
        stage2_transport_type, stage2_trucks_count, stage2_train_cars_count, stage2_hours,
        delivery_city_name, total_hours, total_delivery_days, full_route, created_at
    )
    select 
        null, p_order_id,
        mining_source_id, mining_source_name, mining_city_name,
        production_location_id, production_location_name, production_city_name,
        production_capacity, storage_capacity, storage_days, storage_days_max,
        distance_mining_to_production, distance_production_to_delivery, total_distance_km,
        stage1_transport_type, stage1_trucks_count, stage1_train_cars_count, stage1_hours,
        stage2_transport_type, stage2_trucks_count, stage2_train_cars_count, stage2_hours,
        v_delivery_city_name, total_hours, total_delivery_days, full_route, now()
    from (
        select 
            -- Информация об источнике
            ms.id as mining_source_id,
            ms.source_name as mining_source_name,
            mc.city_name as mining_city_name,
            
            -- Информация о производстве
            l.id as production_location_id,
            l.location_name as production_location_name,
            pc.city_name as production_city_name,
            l.production_capacity,
            l.storage_capacity,
            l.storage_days_max,
            
            -- Этап 1: добыча -> производство
            mtp.distance_km as distance_mining_to_production,
            mtp.transport_type as stage1_transport_type,
            
            -- ОКОННАЯ ФУНКЦИЯ: Минимальное расстояние до клиента
            min(coalesce(r.distance_km, 999999)) over (
                partition by ms.id, l.id
            ) as distance_production_to_delivery_calc,
            
            coalesce(r.distance_km, 0) as distance_production_to_delivery,
            coalesce(r.transport_type, 'rail') as stage2_transport_type,
            
            -- Общее расстояние
            mtp.distance_km + coalesce(r.distance_km, 0) as total_distance_km,
            
            -- ОКОННАЯ ФУНКЦИЯ: Ранжирование маршрутов по расстоянию
            row_number() over (
                partition by ms.id
                order by mtp.distance_km + coalesce(r.distance_km, 0) asc
            ) as route_rank,
            
            -- ОКОННАЯ ФУНКЦИЯ: Общий ранг (для выбора лучшего)
            row_number() over (
                order by mtp.distance_km + coalesce(r.distance_km, 0) asc,
                         l.production_capacity desc
            ) as overall_rank,
            
            -- Расчет дней хранения
            case 
                when v_required_volume / l.production_capacity < 1 then 2
                when v_required_volume / l.production_capacity < 3 then 5
                when v_required_volume / l.production_capacity < 7 then 10
                else least(15, l.storage_days_max)
            end as storage_days,
            
            -- Транспорт этап 1
            case when mtp.transport_type = 'truck' 
                then ceil(v_required_volume / c_truck_capacity) else 0 
            end as stage1_trucks_count,
            
            case when mtp.transport_type = 'truck' 
                then 0 else ceil(v_required_volume / c_train_car_capacity) 
            end as stage1_train_cars_count,
            
            case when mtp.transport_type = 'truck' 
                then round(mtp.distance_km / c_truck_speed, 1)
                else round(mtp.distance_km / c_train_speed, 1)
            end as stage1_hours,
            
            -- Транспорт этап 2
            case when coalesce(r.transport_type, 'rail') = 'truck'
                then ceil(v_required_volume / c_truck_capacity) else 0 
            end as stage2_trucks_count,
            
            case when coalesce(r.transport_type, 'rail') = 'truck'
                then 0 else ceil(v_required_volume / c_train_car_capacity) 
            end as stage2_train_cars_count,
            
            case when coalesce(r.transport_type, 'rail') = 'truck'
                then round(coalesce(r.distance_km, 0) / c_truck_speed, 1)
                else round(coalesce(r.distance_km, 0) / c_train_speed, 1)
            end as stage2_hours,
            
            -- Общее время
            case when mtp.transport_type = 'truck' 
                then round(mtp.distance_km / c_truck_speed, 1)
                else round(mtp.distance_km / c_train_speed, 1)
            end + 
            case when coalesce(r.transport_type, 'rail') = 'truck'
                then round(coalesce(r.distance_km, 0) / c_truck_speed, 1)
                else round(coalesce(r.distance_km, 0) / c_train_speed, 1)
            end + 
            (case 
                when v_required_volume / l.production_capacity < 1 then 2
                when v_required_volume / l.production_capacity < 3 then 5
                when v_required_volume / l.production_capacity < 7 then 10
                else least(15, l.storage_days_max)
            end * 24) as total_hours,
            
            -- Общее количество дней
            ceil((
                case when mtp.transport_type = 'truck' 
                    then round(mtp.distance_km / c_truck_speed, 1)
                    else round(mtp.distance_km / c_train_speed, 1)
                end + 
                case when coalesce(r.transport_type, 'rail') = 'truck'
                    then round(coalesce(r.distance_km, 0) / c_truck_speed, 1)
                    else round(coalesce(r.distance_km, 0) / c_train_speed, 1)
                end + 
                (case 
                    when v_required_volume / l.production_capacity < 1 then 2
                    when v_required_volume / l.production_capacity < 3 then 5
                    when v_required_volume / l.production_capacity < 7 then 10
                    else least(15, l.storage_days_max)
                end * 24)
            ) / 24) as total_delivery_days,
            
            -- Полный маршрут
            concat(
                ms.source_name, ' (', mc.city_name, ') -> [',
                mtp.distance_km, 'km] -> ',
                l.location_name, ' [',
                case 
                    when v_required_volume / l.production_capacity < 1 then 2
                    when v_required_volume / l.production_capacity < 3 then 5
                    when v_required_volume / l.production_capacity < 7 then 10
                    else least(15, l.storage_days_max)
                end, 'd] -> [',
                coalesce(r.distance_km, 0), 'km] -> ',
                v_delivery_city_name
            ) as full_route
            
        from mining_sources ms
        inner join cities mc on ms.city_id = mc.id
        inner join mining_to_production mtp on ms.id = mtp.mining_source_id
        inner join location l on mtp.production_location_id = l.id
        inner join cities pc on l.region_id = pc.region_id
        left join routes r on pc.id = r.from_city_id and r.to_city_id = v_delivery_city_id
        
        where ms.daily_capacity >= v_required_volume
          and ms.reserves >= v_required_volume
          and l.production_capacity >= v_required_volume
          and l.statuses_id = 1
    ) as ranked_routes
    where overall_rank = 1
    limit 1;
    
end ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!50003 DROP PROCEDURE IF EXISTS `get_delivery_report` */;
/*!50003 SET @saved_cs_client      = @@character_set_client */ ;
/*!50003 SET @saved_cs_results     = @@character_set_results */ ;
/*!50003 SET @saved_col_connection = @@collation_connection */ ;
/*!50003 SET character_set_client  = utf8mb4 */ ;
/*!50003 SET character_set_results = utf8mb4 */ ;
/*!50003 SET collation_connection  = utf8mb4_0900_ai_ci */ ;
/*!50003 SET @saved_sql_mode       = @@sql_mode */ ;
/*!50003 SET sql_mode              = 'NO_AUTO_VALUE_ON_ZERO' */ ;
DELIMITER ;;
CREATE DEFINER=`mysql`@`%` PROCEDURE `get_delivery_report`(IN p_order_id INT)
BEGIN
    SELECT 
        CONCAT('ORDER #', drs.order_id) AS header,
        CONCAT('Mining: ', drs.mining_source_name, ' (', drs.mining_city_name, ')') AS stage1,
        CONCAT('  Distance: ', drs.distance_mining_to_production, ' km, ',
               IF(drs.stage1_transport_type='truck', CONCAT(drs.stage1_trucks_count, ' trucks'),
                  CONCAT(drs.stage1_train_cars_count, ' train cars'))) AS stage1_transport,
        CONCAT('Production: ', drs.production_location_name, ' (', drs.production_city_name, ')') AS stage2,
        CONCAT('  Capacity: ', drs.production_capacity, ' t/day, Storage: ', drs.storage_days, ' days') AS stage2_info,
        CONCAT('Delivery: ', drs.delivery_city_name) AS stage3,
        CONCAT('  Distance: ', drs.distance_production_to_delivery, ' km, ',
               IF(drs.stage2_transport_type='truck', CONCAT(drs.stage2_trucks_count, ' trucks'),
                  CONCAT(drs.stage2_train_cars_count, ' train cars'))) AS stage3_transport,
        CONCAT('TOTAL: ', drs.total_distance_km, ' km, ', drs.total_delivery_days, ' days') AS total
    FROM delivery_routes_summary drs
    WHERE drs.order_id = p_order_id;
END ;;
DELIMITER ;
/*!50003 SET sql_mode              = @saved_sql_mode */ ;
/*!50003 SET character_set_client  = @saved_cs_client */ ;
/*!50003 SET character_set_results = @saved_cs_results */ ;
/*!50003 SET collation_connection  = @saved_col_connection */ ;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-12-14 20:38:07
