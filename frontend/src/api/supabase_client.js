// Supabase JS Client Integration for Frontend (Person 4: D)
import { createClient } from '@supabase/supabase-js';

const SUPABASE_URL = import.meta.env.VITE_SUPABASE_URL || '';
const SUPABASE_ANON_KEY = import.meta.env.VITE_SUPABASE_ANON_KEY || '';

export const supabase = (SUPABASE_URL && SUPABASE_ANON_KEY)
  ? createClient(SUPABASE_URL, SUPABASE_ANON_KEY)
  : null;

export function subscribeToRealtimeAlerts(onNewAlert) {
  if (!supabase) return null;

  return supabase
    .channel('realtime_composite_alerts')
    .on('postgres_changes', { event: 'INSERT', schema: 'public', table: 'composite_alerts' }, (payload) => {
      onNewAlert(payload.new);
    })
    .subscribe();
}
