# coding:utf-8
import time
import argparse
from predict_forest_canopy_height import predictModel


def forestCanopyEstimate(model_Path, imgPath, GoogleEarthEmbeddingPath, saveRasterPath):
    """
    forest canopy height estimate using deep learning
    """
    try:
        predictModel(model_Path, imgPath, GoogleEarthEmbeddingPath, saveRasterPath)
        
    except Exception as e:
        print("catch error:" + e)
    

if __name__ == '__main__':

    timeS = time.time()
    parse = argparse.ArgumentParser()
    parse.add_argument("--modelPath", type=str,
                    help="prepared model path", default="Forest_Canopy_Height_Model.onnx") 
    
    parse.add_argument("--imgPath", type=str, help="T1 raster path",
                    default=r"G:\10米高度\新的输入影像\S2_S2_GEDI_GreenHeart_10meter_2020.tif")
    parse.add_argument("--GoogleEarthEmbeddingPath", type=str, help="T1 raster path",
                    default=r"G:\10米高度\新的输入影像\GoogleEarthEmbeddingImgPath.tif")
    
    parse.add_argument("--saveRasterpath", type=str, help="save raster path",
                    default="ForestHeight_10m_2020.tif")
    
    args = parse.parse_args()
    model_Path = args.modelPath
    imgPath = args.imgPath
    GoogleEarthEmbeddingPath = args.GoogleEarthEmbeddingPath
    saveRasterPath = args.saveRasterpath

    forestCanopyEstimate(model_Path, imgPath, GoogleEarthEmbeddingPath, saveRasterPath)

    timeE = time.time()
    print("time cost: ", (timeE - timeS), "s")