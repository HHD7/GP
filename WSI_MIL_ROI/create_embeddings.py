import h5py

from utils.download_tiles import createBagsFromFolder

import numpy as np
import pandas as pd
import os

import json
import requests

createBagsFromFolder(
    slide_data="slide_data/BRCA_TP53.csv",
    hdf5_file="BRCA_TP53_20x_.hdf5",
    num=342,
    label_tag="tp53",
    magnification=20
)