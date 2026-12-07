import sys
import time

import numpy as np

from PyQt6.QtWidgets import QFrame, QVBoxLayout
from Plotter import *

class MainWidget(QFrame):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.initStaticPlot()
        self.initDynamicPlot()

def initUI(self):
    layout = QVBoxLayout(self)

    self.static_canvas = Plotter()
    layout.addWidget(self.static_canvas)

    self.dynamic_canvas = Plotter()
    layout.addWidget(self.dynamic_canvas)

def initStaticPlot(self):
    t = np.linspace(0, 10, 501)
    y = np.cos(t)

    self._static_canvas.plot(t, y,'.')

def initDynamicPlot(self):
    # self._dynamic_ax = self.dynamic_canvas.figure.subplots()
    self.xdata = np.linspace(0, 10, 101)
    self._update_ydata()

    self._line, = self._dynamic_canvas.plot(self.xdata, self.ydata)


    self.data_timer = self.dynamic_canvas.new_timer(1)
    self.data_timer.add_callback(self._update_ydata)
    self.data_timer.start()

    self.drawing_timer = self.dynamic_canvas.new_timer(20)
    self.drawing_timer.add_callback(self._update_canvas)
    self.drawing_timer.start()

def _update_ydata(self):
    # Shift the sinusoid as a function of time.
    self.ydata = np.sin(self.xdata + time.time())

def _update_canvas(self):
    self._line.set_data(self.xdata, self.ydata)
    # It should be safe to use the synchronous draw() method for most drawing
    # frequencies, but it is safer to use draw_idle().
    self._line.figure.canvas.draw_idle()