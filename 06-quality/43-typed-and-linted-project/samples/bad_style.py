import os
import sys
from json import *


def add_item(item, bucket=[]):
    bucket.append(item)
    unused = 1
    if item == None:
        return None
    return bucket
