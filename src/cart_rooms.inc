; The kit's table of rooms. There is one.
RoomSlice  .byte SL_MENU
RoomInitLo .byte <(CaInit-1)
RoomInitHi .byte >(CaInit-1)
RoomWorkLo .byte <(CaWork-1)
RoomWorkHi .byte >(CaWork-1)
RoomKernLo .byte <(CaKernel-1)
RoomKernHi .byte >(CaKernel-1)
