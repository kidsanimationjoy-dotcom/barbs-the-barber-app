import React from "react";
import { ScrollView, StyleSheet, View } from "react-native";

import { BookingScreen } from "@/components/barbs/booking";
import { BarberClientsScreen, BarberQueueScreen, BarberScheduleScreen } from "@/components/barbs/barber-screens";
import { CustomerVisitsScreen, ProfileScreen, RewardsScreen } from "@/components/barbs/customer-screens";
import { HomeDashboard } from "@/components/barbs/home";
import {
  OwnerBookingsScreen,
  OwnerCustomersScreen,
  OwnerMoreScreen,
  OwnerReportsScreen,
  OwnerShopScreen,
  OwnerStockScreen,
} from "@/components/barbs/owner-screens";
import { C } from "@/components/barbs/ui";
import { useDemo } from "@/lib/demo/context";
import type { AppSection, DemoRole } from "@/lib/demo/types";

function RoleSection({ role, section, go }: {
  role: DemoRole;
  section: AppSection;
  go: (next: AppSection) => void;
}) {
  if (section === "home") return <HomeDashboard go={go} />;

  if (role === "customer") {
    switch (section) {
      case "book": return <BookingScreen onFinished={() => go("visits")} />;
      case "visits": return <CustomerVisitsScreen go={go} />;
      case "rewards": return <RewardsScreen />;
      case "profile": return <ProfileScreen />;
      default: return <HomeDashboard go={go} />;
    }
  }

  if (role === "barber") {
    switch (section) {
      case "schedule": return <BarberScheduleScreen />;
      case "queue": return <BarberQueueScreen />;
      case "clients": return <BarberClientsScreen />;
      case "profile": return <ProfileScreen />;
      default: return <HomeDashboard go={go} />;
    }
  }

  switch (section) {
    case "bookings": return <OwnerBookingsScreen />;
    case "shop": return <OwnerShopScreen />;
    case "stock": return <OwnerStockScreen />;
    case "more": return <OwnerMoreScreen go={go} />;
    case "customers": return <OwnerCustomersScreen />;
    case "reports": return <OwnerReportsScreen go={go} />;
    case "profile": return <ProfileScreen />;
    default: return <HomeDashboard go={go} />;
  }
}

export default function HomeScreen() {
  const { user, activeSection, setActiveSection } = useDemo();
  if (!user) return <View style={styles.screen} />;

  const section = activeSection as AppSection;
  const go = (next: AppSection) => setActiveSection(next);

  return (
    <View style={styles.screen}>
      <ScrollView
        style={styles.scroll}
        contentContainerStyle={styles.content}
        showsVerticalScrollIndicator={false}
        keyboardShouldPersistTaps="handled"
      >
        <RoleSection role={user.role} section={section} go={go} />
      </ScrollView>
    </View>
  );
}

const styles = StyleSheet.create({
  screen: { flex: 1, backgroundColor: C.paper },
  scroll: { flex: 1 },
  content: { width: "100%", maxWidth: 720, alignSelf: "center", paddingHorizontal: 18, paddingTop: 16, paddingBottom: 28, gap: 14 },
});
