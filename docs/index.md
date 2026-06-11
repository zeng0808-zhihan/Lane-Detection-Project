# 自动驾驶车道线检测系统

> 本项目基于 [littlemountainman/model](https://github.com/littlemountainman/model) 二次开发  
> 课程：机器学习期末考试  
> 作者：曾志韩  
> 日期：2026年6月

## 项目简介

本项目实现了一个**基于计算机视觉的车道线检测系统**，能够从道路图像中实时识别车道线。

## 主要功能

- 图像预处理（灰度化、高斯滤波）
- Canny 边缘检测
- 感兴趣区域（ROI）提取
- Hough 变换车道线拟合
- 车道线可视化

## 技术栈

| 技术 | 说明 |
|------|------|
| Python | 编程语言 |
| OpenCV | 图像处理 |
| NumPy | 数值计算 |

## 检测效果

![车道线检测结果](images/result.png)

## 快速开始

`ash
pip install opencv-python numpy
python simple_lane.py
