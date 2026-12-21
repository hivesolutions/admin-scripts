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

import admin_scripts.base.join as join


class JoinTest(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()

    def tearDown(self):
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_join_files(self):
        self._write("first.js", b"first\n")
        self._write("second.js", b"second\n")
        self._write(
            "bundle.join.json", b'{"bundle.js": {"files": ["first.js", "second.js"]}}'
        )
        join.join_files(os.path.join(self.temp_dir, "bundle.join.json"))
        self.assertEqual(self._read("bundle.js"), b"first\n\nsecond\n")

    def test_join_files_windows(self):
        self._write("first.js", b"first\r\n")
        self._write("second.js", b"second\r\n")
        self._write(
            "bundle.join.json", b'{"bundle.js": {"files": ["first.js", "second.js"]}}'
        )
        join.join_files(os.path.join(self.temp_dir, "bundle.join.json"))
        self.assertEqual(self._read("bundle.js"), b"first\r\n\r\nsecond\r\n")

    def test_join_files_mixed(self):
        self._write("first.js", b"first\n")
        self._write("second.js", b"second\r\n")
        self._write(
            "bundle.join.json", b'{"bundle.js": {"files": ["first.js", "second.js"]}}'
        )
        join.join_files(os.path.join(self.temp_dir, "bundle.join.json"))
        self.assertEqual(self._read("bundle.js"), b"first\r\n\r\nsecond\r\n")

    def _write(self, name, contents):
        file = open(os.path.join(self.temp_dir, name), "wb")
        try:
            file.write(contents)
        finally:
            file.close()

    def _read(self, name):
        file = open(os.path.join(self.temp_dir, name), "rb")
        try:
            return file.read()
        finally:
            file.close()
