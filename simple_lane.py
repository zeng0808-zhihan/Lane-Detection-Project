import cv2
import numpy as np

print('OpenCV版本:', cv2.__version__)

# 创建测试图片
img = np.zeros((720, 1280, 3), dtype=np.uint8)

# 画两条车道线
cv2.line(img, (400, 720), (580, 500), (0, 255, 0), 8)
cv2.line(img, (880, 720), (700, 500), (0, 255, 0), 8)

# 画道路区域
pts = np.array([[300, 720], [580, 480], [700, 480], [980, 720]], np.int32)
cv2.fillPoly(img, [pts], (50, 50, 50))

# 添加文字
cv2.putText(img, 'Lane Detection Demo', (450, 100), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

cv2.imshow('Lane Detection - Press any key to exit', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
