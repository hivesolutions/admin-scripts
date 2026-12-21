#!/usr/bin/python
# -*- coding: utf-8 -*-

# Hive Administration Scripts
# Copyright (c) 2008-2025 Hive Solutions Lda.
#
# This file is part of Hive Administration Scripts.
#
# Hive Administration Scripts is free software: you can redistribute it and/or modify
# it under the terms of the Apache License as published by the Apache
# Foundation, either version 2.0 of the License, or (at your option) any
# later version.
#
# Hive Administration Scripts is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# Apache License for more details.
#
# You should have received a copy of the Apache License along with
# Hive Administration Scripts. If not, see <http://www.apache.org/licenses/>.

__author__ = "João Magalhães <joamag@hive.pt>"
""" The author(s) of the module """

__copyright__ = "Copyright (c) 2008-2025 Hive Solutions Lda."
""" The copyright for the module """

__license__ = "Apache License, Version 2.0"
""" The license for the module """

import os
import shutil
import tempfile
import unittest

import admin_scripts.base.jssource as jssource

try:
    import jsbeautifier
except ImportError:
    jsbeautifier = None


class JssourceTest(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.file_path = os.path.join(self.temp_dir, "file.js")

    def tearDown(self):
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    @unittest.skipIf(jsbeautifier == None, "jsbeautifier not available")
    def test_jssource_file(self):
        self._write(b"var first = 1;\r\nvar second = 2;\r\n")
        jssource.jssource_file(self.file_path)
        self.assertEqual(self._read(), b"var first = 1;\nvar second = 2;\n")

    def _write(self, contents):
        file = open(self.file_path, "wb")
        try:
            file.write(contents)
        finally:
            file.close()

    def _read(self):
        file = open(self.file_path, "rb")
        try:
            return file.read()
        finally:
            file.close()
