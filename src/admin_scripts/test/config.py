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

import unittest

import admin_scripts.config.development as development

WINDOWS_EXTENSIONS = ("bat", "csproj", "sln", "vcproj")


class ConfigTest(unittest.TestCase):

    def test_encoding(self):
        newlines = self._newlines(development.encoding.configurations)
        self.assertEqual(newlines["py"], set((False,)))
        self.assertEqual(newlines["js"], set((False,)))
        for extension, values in newlines.items():
            windows = extension in WINDOWS_EXTENSIONS
            self.assertEqual(values, set((windows,)), extension)

    def test_stylesheets(self):
        for configuration in development.stylesheets.configurations:
            self.assertEqual(configuration["windows_newline"], False)

    def test_trailing_spaces(self):
        newlines = self._newlines(development.trailing_spaces.configurations)
        self.assertEqual(newlines["py"], set((False,)))
        self.assertEqual(newlines["js"], set((False,)))
        for extension, values in newlines.items():
            windows = extension in WINDOWS_EXTENSIONS
            self.assertEqual(values, set((windows,)), extension)

    def _newlines(self, configurations):
        newlines = dict()
        for configuration in configurations:
            for extension in configuration["file_extensions"]:
                values = newlines.setdefault(extension, set())
                values.add(configuration["windows_newline"])
        return newlines
