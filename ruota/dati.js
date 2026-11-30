/* creato da _strumenti/ruota.py: non modificare a mano */
window.RUOTA = {
 "lettere": [
  "M",
  "P",
  "C",
  "S",
  "B",
  "T",
  "V",
  "D",
  "L",
  "N"
 ],
 "suonoLettera": {
  "M": "../lettere-ponte/audio/m.wav",
  "L": "../lettere-ponte/audio/l.wav",
  "N": "../lettere-ponte/audio/n.wav"
 },
 "sillabe": {
  "MA": "../sillabe/audio/ma.wav",
  "NO": "../sillabe/audio/no.wav",
  "MEN": "../sillabe-difficili/audio/men.wav",
  "TA": "../sillabe/audio/ta.wav",
  "MON": "../sillabe-difficili/audio/mon.wav",
  "DO": "../sillabe/audio/do.wav",
  "TE": "../sillabe/audio/te.wav",
  "TO": "../sillabe/audio/to.wav",
  "PA": "../sillabe/audio/pa.wav",
  "NE": "../sillabe/audio/ne.wav",
  "PO": "../sillabe/audio/po.wav",
  "DA": "../sillabe/audio/da.wav",
  "STA": "../sillabe-difficili/audio/sta.wav",
  "PE": "../sillabe/audio/pe.wav",
  "SCE": "../sillabe-difficili/audio/sce.wav",
  "DE": "../sillabe/audio/de.wav",
  "CA": "../sillabe/audio/ca.wav",
  "SA": "../sillabe/audio/sa.wav",
  "CAL": "../lettere-ponte/audio/cal.wav",
  "ZA": "../sillabe/audio/za.wav",
  "CAM": "../lettere-ponte/audio/cam.wav",
  "CAR": "../lettere-ponte/audio/car.wav",
  "DI": "../sillabe/audio/di.wav",
  "BA": "../sillabe/audio/ba.wav",
  "DEN": "../sillabe-difficili/audio/den.wav",
  "CE": "../sillabe/audio/ce.wav",
  "NA": "../sillabe/audio/na.wav",
  "SO": "../sillabe/audio/so.wav"
 },
 "p": "W3sidyI6ICJNQU5PIiwgInMiOiBbIk1BIiwgIk5PIl0sICJpbSI6ICJpbWcvNzY2NjdiMTk5Ny53ZWJwIiwgImEiOiAiLi4vc2lsbGFiZS9hdWRpby9tYW5vLndhdiJ9LCB7InciOiAiTUVOVEEiLCAicyI6IFsiTUVOIiwgIlRBIl0sICJpbSI6ICJpbWcvNWI2YTQzMzI0Yi53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9tZW50YS53YXYifSwgeyJ3IjogIk1PTkRPIiwgInMiOiBbIk1PTiIsICJETyJdLCAiaW0iOiAiaW1nL2Y4YjlkZTE1NTUud2VicCIsICJhIjogIi4uL2xldHRlcmUtcG9udGUvYXVkaW8vbW9uZG8ud2F2In0sIHsidyI6ICJMQVRURSIsICJzIjogWyJMQVQiLCAiVEUiXSwgImltIjogImltZy8wYjMwNzY4MzBmLndlYnAiLCAiYSI6ICIuLi9zaWxsYWJlL2F1ZGlvL2xhdHRlLndhdiJ9LCB7InciOiAiTEVUVE8iLCAicyI6IFsiTEVUIiwgIlRPIl0sICJpbSI6ICJpbWcvNWRhNzE4YzQ4Zi53ZWJwIiwgImEiOiAiLi4vc2lsbGFiZS9hdWRpby9sZXR0by53YXYifSwgeyJ3IjogIlBBTkUiLCAicyI6IFsiUEEiLCAiTkUiXSwgImltIjogImltZy80NWVkYzk5MWZhLndlYnAiLCAiYSI6ICIuLi9zaWxsYWJlL2F1ZGlvL3BhbmUud2F2In0sIHsidyI6ICJQQUxNQSIsICJzIjogWyJQQUwiLCAiTUEiXSwgImltIjogImltZy8xODM5M2M3MzFhLndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL3BhbG1hLndhdiJ9LCB7InciOiAiUE9MUE8iLCAicyI6IFsiUE9MIiwgIlBPIl0sICJpbSI6ICJpbWcvMzFkMDc5YTdjNy53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9wb2xwby53YXYifSwgeyJ3IjogIlBPTlRFIiwgInMiOiBbIlBPTiIsICJURSJdLCAiaW0iOiAiaW1nLzk0NGQ1MWNiMjMud2VicCIsICJhIjogIi4uL2xldHRlcmUtcG9udGUvYXVkaW8vcG9udGUud2F2In0sIHsidyI6ICJQT1JUQSIsICJzIjogWyJQT1IiLCAiVEEiXSwgImltIjogImltZy80ODVmYTQ4N2ZlLndlYnAiLCAiYSI6ICIuLi9zaWxsYWJlL2F1ZGlvL3BvcnRhLndhdiJ9LCB7InciOiAiUEFOREEiLCAicyI6IFsiUEFOIiwgIkRBIl0sICJpbSI6ICJpbWcvNzFmMDc1YzFmYi53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9wYW5kYS53YXYifSwgeyJ3IjogIlBBU1RBIiwgInMiOiBbIlBBIiwgIlNUQSJdLCAiaW0iOiAiaW1nL2NhZDIwZTVkMWMud2VicCIsICJhIjogIi4uL3NpbGxhYmUtZGlmZmljaWxpL2F1ZGlvL3Bhc3RhLndhdiJ9LCB7InciOiAiUEVTQ0UiLCAicyI6IFsiUEUiLCAiU0NFIl0sICJpbSI6ICJpbWcvMDkxZjllYmJkYi53ZWJwIiwgImEiOiAiLi4vc2lsbGFiZS9hdWRpby9wZXNjZS53YXYifSwgeyJ3IjogIlBJRURFIiwgInMiOiBbIlBJRSIsICJERSJdLCAiaW0iOiAiaW1nLzA3OWI2NmIzZDkud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vcGllZGUud2F2In0sIHsidyI6ICJDQVNBIiwgInMiOiBbIkNBIiwgIlNBIl0sICJpbSI6ICJpbWcvYTQ5ZDYwMzRlYy53ZWJwIiwgImEiOiAiLi4vc2lsbGFiZS9hdWRpby9jYXNhLndhdiJ9LCB7InciOiAiQ0FMWkEiLCAicyI6IFsiQ0FMIiwgIlpBIl0sICJpbSI6ICJpbWcvMmQ2ODJiZDVmYi53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9jYWx6YS53YXYifSwgeyJ3IjogIkNBTVBPIiwgInMiOiBbIkNBTSIsICJQTyJdLCAiaW0iOiAiaW1nLzE3NjkxNTc0YjUud2VicCIsICJhIjogIi4uL2xldHRlcmUtcG9udGUvYXVkaW8vY2FtcG8ud2F2In0sIHsidyI6ICJDQVJUQSIsICJzIjogWyJDQVIiLCAiVEEiXSwgImltIjogImltZy8wZDljODU5ZDA4LndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL2NhcnRhLndhdiJ9LCB7InciOiAiQ0FSTkUiLCAicyI6IFsiQ0FSIiwgIk5FIl0sICJpbSI6ICJpbWcvNjI2NTIyNGRkOC53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9jYXJuZS53YXYifSwgeyJ3IjogIlNPTERJIiwgInMiOiBbIlNPTCIsICJESSJdLCAiaW0iOiAiaW1nLzNiMjU1YjY2NDcud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vc29sZGkud2F2In0sIHsidyI6ICJTQUxUTyIsICJzIjogWyJTQUwiLCAiVE8iXSwgImltIjogImltZy9hY2E5YTg5NTdiLndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL3NhbHRvLndhdiJ9LCB7InciOiAiU0NBUlBBIiwgInMiOiBbIlNDQVIiLCAiUEEiXSwgImltIjogImltZy8yOGVjYzU4YjMwLndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL3NjYXJwYS53YXYifSwgeyJ3IjogIkJPQ0NBIiwgInMiOiBbIkJPQyIsICJDQSJdLCAiaW0iOiAiaW1nL2NlMGRlZGYzNmUud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vYm9jY2Eud2F2In0sIHsidyI6ICJCT1JTQSIsICJzIjogWyJCT1IiLCAiU0EiXSwgImltIjogImltZy80YzBjZDMyYzI2LndlYnAiLCAiYSI6ICIuLi9zaWxsYWJlL2F1ZGlvL2JvcnNhLndhdiJ9LCB7InciOiAiQk9NQkEiLCAicyI6IFsiQk9NIiwgIkJBIl0sICJpbSI6ICJpbWcvYTFjM2QxOGMxYi53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby9ib21iYS53YXYifSwgeyJ3IjogIkJBTkNBIiwgInMiOiBbIkJBTiIsICJDQSJdLCAiaW0iOiAiaW1nL2JmYzczNjkxMGQud2VicCIsICJhIjogIi4uL2xldHRlcmUtcG9udGUvYXVkaW8vYmFuY2Eud2F2In0sIHsidyI6ICJCQVJDQSIsICJzIjogWyJCQVIiLCAiQ0EiXSwgImltIjogImltZy9kZmM5NGM5Y2NhLndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL2JhcmNhLndhdiJ9LCB7InciOiAiVEVOREEiLCAicyI6IFsiVEVOIiwgIkRBIl0sICJpbSI6ICJpbWcvODYxNGRjM2YwNS53ZWJwIiwgImEiOiAiLi4vc2lsbGFiZS9hdWRpby90ZW5kYS53YXYifSwgeyJ3IjogIlRPUlRBIiwgInMiOiBbIlRPUiIsICJUQSJdLCAiaW0iOiAiaW1nLzQ4YThiZjBjZmYud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vdG9ydGEud2F2In0sIHsidyI6ICJWT0xQRSIsICJzIjogWyJWT0wiLCAiUEUiXSwgImltIjogImltZy8zYTA5NTEwOTY5LndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL3ZvbHBlLndhdiJ9LCB7InciOiAiVkVOVE8iLCAicyI6IFsiVkVOIiwgIlRPIl0sICJpbSI6ICJpbWcvN2U5YzZjYjM5My53ZWJwIiwgImEiOiAiLi4vbGV0dGVyZS1wb250ZS9hdWRpby92ZW50by53YXYifSwgeyJ3IjogIkRFTlRFIiwgInMiOiBbIkRFTiIsICJURSJdLCAiaW0iOiAiaW1nL2ZmMjY2Njg3ZjIud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vZGVudGUud2F2In0sIHsidyI6ICJET0xDRSIsICJzIjogWyJET0wiLCAiQ0UiXSwgImltIjogImltZy9mNjg3NDBmMWRmLndlYnAiLCAiYSI6ICIuLi9sZXR0ZXJlLXBvbnRlL2F1ZGlvL2RvbGNlLndhdiJ9LCB7InciOiAiTkFTTyIsICJzIjogWyJOQSIsICJTTyJdLCAiaW0iOiAiaW1nLzYwN2I1OTM0ZTkud2VicCIsICJhIjogIi4uL3NpbGxhYmUvYXVkaW8vbmFzby53YXYifV0="
};
