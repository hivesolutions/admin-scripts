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
import sys
import shutil
import tempfile
import unittest

import admin_scripts.base.encoding as encoding


class EncodingTest(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.mkdtemp()
        self.file_path = os.path.join(self.temp_dir, "file.txt")

    def tearDown(self):
        if self.temp_dir in sys.path:
            sys.path.remove(self.temp_dir)
        sys.modules.pop("windows", None)
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def test_convert_encoding(self):
        self._write(b"first\r\nsecond\r\n")
        encoding.convert_encoding(self.file_path, "utf-8", "utf-8")
        self.assertEqual(self._read(), b"first\nsecond\n")

    def test_convert_encoding_windows(self):
        self._write(b"first\nsecond\n")
        encoding.convert_encoding(
            self.file_path, "utf-8", "utf-8", windows_newline=True
        )
        self.assertEqual(self._read(), b"first\r\nsecond\r\n")

    def test_main(self):
        self._write(b"first\r\nsecond\r\n")
        with self.assertRaises(SystemExit) as context:
            self._main(["encoding", self.file_path])
        self.assertEqual(context.exception.code, 0)
        self.assertEqual(self._read(), b"first\nsecond\n")

    def test_main_unix(self):
        self._write(b"first\r\nsecond\r\n")
        with self.assertRaises(SystemExit) as context:
            self._main(["encoding", self.file_path, "-u"])
        self.assertEqual(context.exception.code, 0)
        self.assertEqual(self._read(), b"first\nsecond\n")

    def test_main_configuration(self):
        self._write(b"first\nsecond\n")
        configuration_path = os.path.join(self.temp_dir, "windows.py")
        file = open(configuration_path, "wb")
        try:
            file.write(b"""configurations = (
    {
        "recursive": False,
        "source_encoding": "utf-8",
        "target_encoding": "utf-8",
        "windows_newline": True,
        "replacements_list": (),
        "file_extensions": (),
        "file_exclusion": (),
    },
)
""")
        finally:
            file.close()
        with self.assertRaises(SystemExit) as context:
            self._main(["encoding", self.file_path, "-c", configuration_path])
        self.assertEqual(context.exception.code, 0)
        self.assertEqual(self._read(), b"first\r\nsecond\r\n")

    def _main(self, arguments):
        argv = sys.argv
        sys.argv = arguments
        try:
            encoding.main()
        finally:
            sys.argv = argv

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
