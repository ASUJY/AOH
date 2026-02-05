SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for fund_info
-- ----------------------------
DROP TABLE IF EXISTS `fund_info`;
CREATE TABLE `fund_info`  (
  `fund_code` varchar(10) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '基金代码',
  `fund_name` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '基金全称',
  `fund_short_name` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '基金简称，简化展示使用',
  `fund_type` varchar(20) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '基金类型（股票型 / 债券型 / 混合型 / 指数型 / QDII 等）',
  `establish_date` date NULL DEFAULT NULL COMMENT '基金成立日期',
  `company_name` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '基金管理人 / 基金公司名称',
  `manager_name` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '现任基金经理姓名',
  `risk_level` varchar(10) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '风险等级（R1-R5、低风险 / 中高风险等）',
  `status` tinyint NOT NULL DEFAULT 1 COMMENT '基金状态(1 = 正常运作，0 = 清盘 / 终止)',
  `create_time` datetime NULL DEFAULT NULL COMMENT '数据入库时间',
  `update_time` datetime NULL DEFAULT NULL COMMENT '数据最后更新时间',
  PRIMARY KEY (`fund_code`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci ROW_FORMAT = Dynamic;

SET FOREIGN_KEY_CHECKS = 1;
