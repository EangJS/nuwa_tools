#!/usr/bin/env python
# -*- coding: utf-8 -*-
import os
import shutil
import glob
import re

# CMAKE_GDB IS AUTOSET BY CMAKE, DO NOT CHANGE IT MANUALLY.
CMAKE_GDB = '/opt/rtk-toolchain/asdk-10.3.1-4354/linux/newlib/bin/arm-none-eabi-gdb'
PROJECT_DIR = os.getcwd()
GNU_SCRIPT = os.path.join(PROJECT_DIR, 'tools', 'meta_tools', 'scripts', 'gnu_utility', 'gnu_script')
FLASH_SCRIPT = os.path.join(GNU_SCRIPT, 'rtl_gdb_flash_write.txt')
EXEC_DIR = os.path.join(PROJECT_DIR, "tools", "meta_tools", "scripts")

print('\033[32m========== gdb load app image ============\033[0m')
shutil.copytree(os.path.join(PROJECT_DIR, 'images'), os.path.join(EXEC_DIR, 'image'), dirs_exist_ok=True)
# Copy image dir:
cmd = 'cd ' + EXEC_DIR +  ' && ' + CMAKE_GDB + ' -x ' + FLASH_SCRIPT

print(' GDB CMD : ', cmd)
os.system(cmd)

# cleanup
shutil.rmtree(os.path.join(EXEC_DIR, 'image'), ignore_errors=True)
