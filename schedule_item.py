from dataclasses import dataclass


@dataclass
class ScheduleItem:
    subject: str
    catalog: str
    section: str
    component: str
    session: str
    units: int
    tot_enrl: int
    cap_enrl: int
    instructor: str

    def get_key(self):
        return (
            self.subject.strip().upper(),
            self.catalog.strip(),
            self.section.strip().upper()
        )

    def format_row(self):
        return (
            f"{self.subject:<8}"
            f"{self.catalog:<9}"
            f"{self.section:<9}"
            f"{self.component:<11}"
            f"{self.session:<9}"
            f"{self.units:<7}"
            f"{self.tot_enrl:<10}"
            f"{self.cap_enrl:<10}"
            f"{self.instructor}"
        )