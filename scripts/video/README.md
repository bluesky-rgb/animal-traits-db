# 试做视频生成脚本

阶段二试验用的竖屏短视频（1080×1920，30fps，约 30 秒，静音）。纯代码绘制，不依赖外部素材。

- `eng.py`：公共绘图与编码工具（字体、文字换行、片头进度条、结尾卡、ffmpeg 编码）
- `v1_frog.py`、`v2_shrimp.py`、`v3_camel.py`：三条样片

在仓库根目录运行：

```
python3 scripts/video/v1_frog.py          # 输出到 trials/videos/
python3 scripts/video/v1_frog.py 7 12     # 只导出第 7、12 秒的预览帧
```

需要 Pillow、ffmpeg 和 Noto Sans CJK 字体。
