/* The Exit Plan replays, the VIP kit and the Q&A: the one file to edit.
   Times are UTC ("Z"). New York is UTC-5 in December, so 12:00 pm New York = 17:00Z.
   After each session: upload the recording to Wistia, paste its media id into `wistia` below, publish. Until an id is
   here, the page shows "processing, check back" in the video frame and checks this file again every minute, so an open
   page picks the video up without a reload.
   `vipWistia` (optional): a second Wistia copy for the VIP pages only (turn downloads on for that copy in Wistia, off for
   the free one). Free pages never load it.
   `transcript`, `slides` (VIP pages only): the Day's transcript PDF and its slides link; each card shows once it is set.
   `still` (optional): the picture shown before play, instead of Wistia's own thumbnail.
   Test any moment with ?now=2026-12-09T20:00:00Z on any replay page. */
window.REPLAY = {
  days: {
    1: { live: '2026-12-08T17:00:00Z', unlock: '2026-12-09T09:53:00Z', wistia: 'l35o0fg73c', still: '/img/replay/day1-thumb.jpg', transcript: '../assets/vip/day1-transcript.pdf', slides: 'https://canva.link/p1gdn78ja5ke6md' },   /* Tue Dec 8. Uploaded Dec 9 (Sean): the free 48 hours run from the upload, to Fri Dec 11 4:53 AM New York; VIP keeps it */
    2: { live: '2026-12-09T17:00:00Z', unlock: '2026-12-09T19:30:00Z', wistia: 'bg3faxiich', transcript: '../assets/vip/day2-transcript.pdf', slides: 'https://canva.link/906iclgzdqti5lu' },   /* Wed Dec 9 */
    3: { live: '2026-12-10T17:00:00Z', unlock: '2026-12-11T06:45:00Z', wistia: 'lwuwhfljsg', transcript: '../assets/vip/day3-transcript.pdf', slides: 'https://canva.link/qm28xusdcu2usdh' },   /* Thu Dec 10. Uploaded Dec 11 6:45 UTC: like Day 1, the free 48 hours run from the upload (to Sun Dec 13 1:45 AM New York); VIP keeps it */
    4: { live: '2026-12-11T17:00:00Z', unlock: '2026-12-11T19:30:00Z', wistia: '' }    /* VIP Q&A, Fri Dec 11 */
  },
  liveMinutes: 90,
  freeHours: 48,                              /* free replays: 48 hours from each unlock, the same window for everyone */
  vipClose: '2026-12-09T18:30:00Z',           /* VIP sales close Wed Dec 9, 1:30 pm New York */
  doorsClose: '2026-12-25T04:59:00Z',         /* The Exit Lab: Thu Dec 24, 11:59 pm New York */
  offerAt: { 2: 3300 },                       /* seconds into the Day 2 recording where The Exit Lab card comes up (about 55 minutes in) */
  /* "watching with you": Sean's call (Dec 5), modelled on Jay's pages. A drifting number between lo and hi, and these names: first names that each appear several times among the real registrants (the mix of the room: mostly women, a third men, US, UK, Europe, India), so no one person is named. */
  watching: { start: 168, lo: 120, hi: 235, names: ['Michelle', 'Anna', 'David', 'Laura', 'Chiara', 'Stephanie', 'Tony', 'Sarah', 'Andrea', 'Simran', 'Michael', 'Danielle', 'Lynn', 'Mark', 'Natalie', 'Shari', 'Steve', 'Maria'] },
  links: {
    program: '../program/',
    vip: '../vip/',
    live: '/live/',
    vipLive: '/vip-live/',
    vipKit: '../vip-kit-7b30e9d4a1c8/',
    heysevo: 'https://hey-sevo-pearl.vercel.app/exit-plan-pass',   /* Ana's 48h HeySevo Pro pass (48h start when claimed). VIP replays only. '' hides it */
    vipWhatsapp: '/vip-whatsapp/',
    calculator: '../exit-number/',
    sprint: 'https://creatingowners.thrivecart.com/the-offer-clarity-sprint/?coupon=SPRINTFREE',
    qaCalendar: '../assets/ana-calin-vip-qa.ics',
    support: 'mailto:anaxcalin@gmail.com'
  }
};
