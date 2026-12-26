; The kit's table of rooms: the game, and the QR code.
RoomSlice  .byte SL_MENU, SL_QR
RoomInitLo .byte <(CaInit-1), <(QrInit-1)
RoomInitHi .byte >(CaInit-1), >(QrInit-1)
RoomWorkLo .byte <(CaWork-1), <(QrWork-1)
RoomWorkHi .byte >(CaWork-1), >(QrWork-1)
RoomKernLo .byte <(CaKernel-1), <(QrKernel-1)
RoomKernHi .byte >(CaKernel-1), >(QrKernel-1)
