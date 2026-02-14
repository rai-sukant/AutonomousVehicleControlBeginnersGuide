""""

dbscan_detector.py

Author : Sukant Rai

"""

import sys
import copy
import itertools
import numpy as np
from collections import deque
from pathlib import Path
from math import sin, cos

abs_dir_path = str(Path(__file__).absolute().parent)


sys.path.append(abs_dir_path + "/../../search/kd_tree")

from kd_tree import KdTree
from rectangle import Rectangle

"""
Class Dbscan detector with the following functions 

https://en.wikipedia.org/wiki/DBSCAN

DBSCAN(DB, distFunc, eps, minPts) {

    

    C := 0                                                  /* Cluster counter */
    for each point P in database DB {
        if label(P) ≠ undefined then continue               /* Previously processed in inner loop */
        Neighbors N := RangeQuery(DB, distFunc, P, eps)     /* Find neighbors */
        if |N| < minPts then {                              /* Density check */
            label(P) := Noise                               /* Label as Noise */
            continue
        }
        C := C + 1                                          /* next cluster label */
        label(P) := C                                       /* Label initial point */
        SeedSet S := N \ {P}                                /* Neighbors to expand */
        for each point Q in S {                             /* Process every seed point Q */
            if label(Q) = Noise then label(Q) := C          /* Change Noise to border point */
            if label(Q) ≠ undefined then continue           /* Previously processed (e.g., border point) */
            label(Q) := C                                   /* Label neighbor */
            Neighbors N := RangeQuery(DB, distFunc, Q, eps) /* Find neighbors */
            if |N| ≥ minPts then {                          /* Density check (if Q is a core point) */
                S := S ∪ N                                  /* Add new neighbors to seed set */
            }
        }
    }
}


RangeQuery(DB, distFunc, Q, eps) {
    Neighbors N := empty list
    for each point P in database DB {                      /* Scan all points in the database */
        if distFunc(Q, P) ≤ eps then {                     /* Compute distance and check epsilon */
            N := N ∪ {P}                                   /* Add to result */
        }
    }
    return N
}



"""



class Dbscan_detector :

    def __init__(self,eps = 0.05 ,min_pts = 5 ):
        pass

        self.pt_cloud_db          
        self.eps = eps         
        self.min_pts = min_pts         
           


    def _distance():
        pass 


    def _segmentation(self,point_cloud) : 

        """
        Private function to segment each points
        point_cloud: Input original point cloud
        Return list of small clusters
        """
        

        pass 

    def _mearge_cluster(self,cluster_list) : 

        """
        Private function to merge small clusters into same large cluster
        cluster_list: Small clusters list
        Return list of merged large clusters
        """



        
        
        pass

    
    a = list 

    for i in  a : 

        break 
 ##################################
