{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "3268426f-3bc2-46c5-8670-4b261abc4d0a",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "4968aa8a-01f9-46b1-82b8-e1851575a3c6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Sensor Data:\n",
      "[ 20  21  22  23  21  22  24  25  23  22 100  24  23  22  21]\n"
     ]
    }
   ],
   "source": [
    "sensor_data = np.array([\n",
    "    20,21,22,23,21,\n",
    "    22,24,25,23,22,\n",
    "    100,24,23,22,21\n",
    "])\n",
    "\n",
    "print(\"Sensor Data:\")\n",
    "print(sensor_data)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "d5296d92-1254-4a02-ba35-e5ee89890e65",
   "metadata": {},
   "outputs": [],
   "source": [
    "#Rolling window statistics window=3"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "8898c37f-ebe6-4500-ba6c-d7908a97b458",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "Rolling Mean:\n",
      "[21.   22.   22.   22.   22.33 23.67 24.   23.33 48.33 48.67 49.   23.\n",
      " 22.  ]\n",
      "\n",
      "Rolling Std:\n",
      "[ 0.81649658  0.81649658  0.81649658  0.81649658  1.24721913  1.24721913\n",
      "  0.81649658  1.24721913 36.53613128 36.30733014 36.06475657  0.81649658\n",
      "  0.81649658]\n",
      "\n",
      "Z-Scores:\n",
      "[-0.39 -0.34 -0.29 -0.23 -0.34 -0.29 -0.18 -0.13 -0.23 -0.29  3.73 -0.18\n",
      " -0.23 -0.29 -0.34]\n",
      "\n",
      "Ouliers : [100]\n"
     ]
    }
   ],
   "source": [
    "window=3\n",
    "\n",
    "rolling_mean=np.array([\n",
    "    np.mean(sensor_data[i:i+window])\n",
    "    for i in range(len(sensor_data)-window+1)\n",
    "])\n",
    "\n",
    "print(\"\\nRolling Mean:\") \n",
    "print(np.round(rolling_mean,2))\n",
    "\n",
    "rolling_std=np.array([\n",
    "    np.std(sensor_data[i:i+window])\n",
    "    for i in range(len(sensor_data)-window+1)\n",
    "])\n",
    "\n",
    "print(\"\\nRolling Std:\")\n",
    "print(rolling_std)\n",
    "\n",
    "mean=np.mean(sensor_data)\n",
    "std=np.std(sensor_data)\n",
    "\n",
    "z_scores=(sensor_data-mean)/std\n",
    "print(\"\\nZ-Scores:\")\n",
    "print(np.round(z_scores,2))\n",
    "\n",
    "outliers=sensor_data[np.abs(z_scores)>2]\n",
    "\n",
    "print(\"\\nOuliers :\",outliers)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5e1319fc-4861-4c9b-92d4-eb9024422098",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
