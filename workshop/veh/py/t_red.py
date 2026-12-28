# which way of making fewer triangles is best
import sys,time; sys.argv=['low.py','bike']; src=open('low.py').read().split('OBJ=[]; GR=')[0]; exec(src)
import trimesh
