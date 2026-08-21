bad_text = r"""{
  "statusCode": 400,
  "traceId": "8f263dce8cfc721fb7e96c46c3022f25",
  "error": {
    "code": "DocumentService.CannotSign",
    "message": "╨Э╨╡ ╨┐╨╛╨╗╤Г╤З╨╕╨╗╨╛╤Б╤М ╨┐╨╛╨┤╨┐╨╕╤Б╨░╤В╤М ╨╜╨░╨║╨╗╨░╨┤╨╜╤Г╤О. Process service request failed. ClusterStatus: \"Success\". HttpStatus: \"BadRequest\". Instance execution failed. ResultCode: \"InvalidEvent\". Errors: [\"\/╨д╨░╨╣╨╗\/╨Ф╨╛╨║╤Г╨╝╨╡╨╜╤В\/╨б╨╛╨┤╨Ш╨╜╤Д╨У╨Ю\/╨б╨▓╨Т╨╛╨┤╨╕╤В\/@╨Ш╨Э╨Э╨д╨Ы - ╨Ш╨Э╨Э 381728666444 ╨╜╨╡ ╤Г╨┤╨╛╨▓╨╗╨╡╤В╨▓╨╛╤А╤П╨╡╤В ╨║╨╛╨╜╤В╤А╨╛╨╗╤М╨╜╨╛╨╝╤Г ╤Б╨╛╨╛╤В╨╜╨╛╤И╨╡╨╜╨╕╤О\"]. FailedEventIndex: 0.",
    "target": "\/v1\/documents\/waybill",
    "details": [
    ]
  }
}  """

normal_text = bad_text.encode("cp866").decode("utf-8")

print(normal_text)
