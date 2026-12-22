"""
Environment variables
"""
from os import environ

print(f"현재 환경변수: {len(environ)}개가 있음")

print(f"HOME: {environ.get("HOME")}")
print(f"HOME: {environ.get("HOME", "HOMELESS")}")
print(f"LOG_LEVEL: {environ.get("LOG_LEVEL", "0")}")