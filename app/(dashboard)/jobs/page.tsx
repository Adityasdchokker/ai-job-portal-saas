"use client";

import { useEffect, useState } from "react";
import { useAuth } from "@/lib/auth";
import { useRouter } from "next/navigation";
import api from "@/lib/api";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import Link from "next/link";
import { formatDate, formatCurrency } from "@/lib/utils";

interface Job {
  id: number;
  title: string;
  description: string;
  location: string;
  remote: boolean;
  salary_min: number;
  salary_max: number;
  job_type: string;
  company_id: number;
  created_at: string;
}

export default function JobsPage() {
  const { isAuthenticated, isLoading } = useAuth();
  const router = useRouter();
  const [jobs, setJobs] = useState<Job[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState("");
  const [location, setLocation] = useState("");

  useEffect(() => {
    if (!isLoading && !isAuthenticated) {
      router.push("/login");
    }
  }, [isAuthenticated, isLoading, router]);

  useEffect(() => {
    if (isAuthenticated) {
      fetchJobs();
    }
  }, [isAuthenticated, search, location]);

  const fetchJobs = async () => {
    try {
      const params: any = {};
      if (search) params.search = search;
      if (location) params.location = location;

      const response = await api.get("/api/jobs", { params });
      setJobs(response.data);
    } catch (error) {
      // Use mock data for portfolio/demo
      console.log("Using mock data for demo");
      const { mockJobs } = await import("@/lib/mockData");
      let filteredJobs = mockJobs;
      if (search) {
        filteredJobs = filteredJobs.filter(job => 
          job.title.toLowerCase().includes(search.toLowerCase()) ||
          job.description.toLowerCase().includes(search.toLowerCase())
        );
      }
      if (location) {
        filteredJobs = filteredJobs.filter(job => 
          job.location.toLowerCase().includes(location.toLowerCase())
        );
      }
      setJobs(filteredJobs);
    } finally {
      setLoading(false);
    }
  };

  if (isLoading || loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-lg">Loading...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="max-w-7xl mx-auto">
        <div className="flex justify-between items-center mb-8">
          <h1 className="text-3xl font-bold">Job Listings</h1>
          <Link href="/jobs/new">
            <Button>Post New Job</Button>
          </Link>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-8">
          <Input
            placeholder="Search jobs..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
          <Input
            placeholder="Location"
            value={location}
            onChange={(e) => setLocation(e.target.value)}
          />
          <Button onClick={fetchJobs}>Filter</Button>
        </div>

        <div className="grid grid-cols-1 gap-6">
          {jobs.map((job) => (
            <Card key={job.id}>
              <CardHeader>
                <div className="flex justify-between items-start">
                  <div>
                    <CardTitle className="text-2xl">{job.title}</CardTitle>
                    <p className="text-gray-600 mt-2">
                      {job.location} {job.remote && "• Remote"}
                    </p>
                  </div>
                  <div className="text-right">
                    {job.salary_min && job.salary_max && (
                      <p className="text-lg font-semibold text-primary-600">
                        {formatCurrency(job.salary_min)} - {formatCurrency(job.salary_max)}
                      </p>
                    )}
                    <p className="text-sm text-gray-500">{job.job_type}</p>
                  </div>
                </div>
              </CardHeader>
              <CardContent>
                <p className="text-gray-700 mb-4 line-clamp-3">{job.description}</p>
                <div className="flex justify-between items-center">
                  <p className="text-sm text-gray-500">Posted {formatDate(job.created_at)}</p>
                  <Link href={`/jobs/${job.id}`}>
                    <Button>View Details</Button>
                  </Link>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>

        {jobs.length === 0 && (
          <div className="text-center py-12">
            <p className="text-gray-500 text-lg">No jobs found. Try adjusting your filters.</p>
          </div>
        )}
      </div>
    </div>
  );
}

