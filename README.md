# Forest Carbon Stock Loss Estimate
This is the official library of estimate forest carbon stock loss.

### Develop environment
```python
python 3.10
gdal == 3.4.3
opencv-python = 4.11.0.86
torch == 2.6.0
tochvision == 0.21.0
rasterio == 1.4.3
geopandas == 1.0.1
scikit-image == 0.25.2
numpy == 1.26.4
onnxruntime-gpu == 1.17.0
```

### 1. Run forest canopy height estimate code
1. Please install the third-party library to support forest canopy estimate, the whl is in whl_tool_V1.0 file. 
```java
pip install predict_forest_canopy_height-0.1-cp310-cp310-win_amd64.whl --user
```
The forest canopy height estimate model can be download from:
https://pan.baidu.com/s/1wDiH_dOhdM1J0-t_pISwxQ PassKey: 1234 

1. The main function of forest canopy height estimate can be seen in main_FCH_estimate.py file.
2. Using the following command to run this function.
```python
python main_FCH_estimate.py --modelPath <the uploaded deep learning model path> --imgPath <Your image path> --GoogleEarthEmbeddingPath <Your google earth embedding path > --saveRasterpath <The estimated forest canopy height image path>
```
1. An example of forest canopy height estimate result can be seen below:
   
![forest change Tool V1.2](./image/forestheight.jpg)


### 2. Run forest change detection predict code
1. To run the forest change detection tool, please download this tool from the following url: https://pan.baidu.com/s/1bnfJR5EhZFK4wUXlfaXKOw Passkey: 1234 

2. Then, you can use this tool to detect large-scale forest change based on the forestChangeToolV1.2, as follows:
   
![forest change Tool V1.2](./image/change_detection_tool.jpg)

1. This tool only support Windows platform, not support Liunx, or MacOS in current time.
2. An example of forest change detection result can be seen below:


### 3. Forest carbon stock loss estimate demo
1. In our research, we selected the Greenheart, China as the study area, and using Sentinel-1, Sentinel-2, Google Earth Embedding data, GEDI and very-high-resolution optical remote sensing images to estimate the carbon stock loss, and the result can be seen below:
   
![forest change Tool V1.2](./image/CarbonStockLoss.jpg) 

### Reference
if you think our work is usefull for you research, please cite it as：
```python
Zhipan Wang, et al. Monitoring Annual Forest Carbon Stock Loss Using Very High-resolution Time Series Remote Sensing Images and Earth-foundational Data: A case study of GreenHeart, China.2025 (Under Review)
```
