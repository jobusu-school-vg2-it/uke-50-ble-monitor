CREATE DATABASE IF NOT EXISTS `ble_monitor` DEFAULT CHARACTER SET utf8mb4;

USE `ble_monitor`;

DROP TABLE IF EXISTS `observations`;
CREATE TABLE `observations` (
    `id` int NOT NULL AUTO_INCREMENT PRIMARY KEY,
    `time_of_observation` datetime NOT NULL,
    `address` text NOT NULL,
    `rssi` int,
    `device_data` json,
    `advertisement_data` json
)