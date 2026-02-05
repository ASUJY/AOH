SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for fund_net_value
-- ----------------------------
DROP TABLE IF EXISTS `fund_net_value`;
CREATE TABLE `fund_net_value`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '自增主键，单表唯一标识',
  `fund_code` varchar(10) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '关联fund_info表的fund_code',
  `net_date` date NOT NULL COMMENT '净值日期(yyyy-MM-dd)',
  `unit_nav` decimal(10, 4) NOT NULL COMMENT '单位净值，精确到小数点后 4 位',
  `accumulated_nav` decimal(10, 4) NOT NULL COMMENT '累计净值（包含分红拆分，反映真实收益）',
  `daily_growth_rate` decimal(8, 4) NULL DEFAULT NULL COMMENT '日增长率（百分比，如 1.25 代表 1.25%）',
  `dividend` decimal(10, 4) NULL DEFAULT NULL COMMENT '当日分红金额，无分红则为 0',
  `split` decimal(10, 4) NULL DEFAULT NULL COMMENT '当日拆分比例，无拆分则为 1',
  PRIMARY KEY (`id` DESC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 91336 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = Dynamic;

SET FOREIGN_KEY_CHECKS = 1;
